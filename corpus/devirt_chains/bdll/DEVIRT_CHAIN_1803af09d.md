# Devirtualized pseudocode — chain bdll_1803af09d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803af09d` |
| seed | `0x17090a35ed5ecf` |
| insns_emulated | `10000` |
| expected_insns | `1497` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3841` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2530 |
| raw mem_writes | 16796 |
| stmts after lifting | 19325 |
| constant-only writes before fold | 16995 |
| constant-only writes after fold  | 16995 |
| byte-stores coalesced | 234 |
| stmts killed by DCE | 16222 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x901d7af40b9f6900
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff008
   rip = 0x3843
```

## CSE common sub-expressions

```
    t1 = (v2957 & v2955)
    t2 = (0x28 + v2942)
    t3 = (v2977 & v2955)
    t4 = (v2942 >> 0x23)
    t5 = zext<?>(v3012)
    t6 = zext<?>(v3015)
    t7 = (v2979 + v2893)
    t8 = (v3016 << 0x23)
    t9 = (v3024 + v2878)
   t10 = (v3039 + v3032)
   t11 = (v3047 - v2903)
   t12 = (v3073 + v3081)
   t13 = (0x8 + v4488)
   t14 = (v4490 & v4492)
   t15 = zext<?>(v4511)
   t16 = (v4512 << 0x23)
   t17 = (v4560 | v4494)
   t18 = (v4754 - v4567)
   t19 = (v4567 + v2870)
   t20 = (v4882 - v4406)
   t21 = (v4890 - v4484)
   t22 = (v4906 + v4898)
   t23 = (v4908 + v4916)
   t24 = (v4936 + v4944)
   t25 = (v5202 * v3458)
   t26 = (v5208 >> 0x5)
   t27 = (v5217 >> 0x12)
   t28 = zext<?>(v5237)
   t29 = zext<?>(v5240)
   t30 = zext<?>(v5248)
   t31 = zext<?>(v5256)
   t32 = (v5264 >> 0x11)
   t33 = (v5273 >> 0x4)
   t34 = zext<?>(v5282)
   t35 = zext<?>(v5298)
   t36 = concat(extract<63:8>(v5299), (extract<7:0>(v5298) ^ extract<7:0>(v5275)))
   t37 = zext<?>(v5327)
   t38 = zext<?>(v5330)
   t39 = zext<?>(v5338)
   t40 = zext<?>(v5346)
   t41 = zext<?>(v5349)
   t42 = concat(extract<63:8>(v5350), (extract<7:0>(v5349) ^ extract<7:0>(v5285)))
   t43 = zext<?>(v5365)
   t44 = zext<?>(v5375)
   t45 = zext<?>(v5383)
   t46 = zext<?>(v5422)
   t47 = zext<?>(v5430)
   t48 = zext<?>(v5438)
   t49 = zext<?>(v5492)
   t50 = zext<?>(v5495)
   t51 = zext<?>(v5503)
   t52 = zext<?>(v5506)
   t53 = zext<?>(v5514)
   t54 = zext<?>(v5522)
   t55 = zext<?>(v5525)
   t56 = zext<?>(v5533)
   t57 = (v5541 >> 0xb)
   t58 = zext<?>(v5550)
   t59 = zext<?>(v5553)
   t60 = zext<?>(v5562)
   t61 = zext<?>(v5565)
   t62 = zext<?>(v5573)
   t63 = zext<?>(v5581)
   t64 = zext<?>(v5584)
   t65 = zext<?>(v5592)
   t66 = zext<?>(v5600)
   t67 = zext<?>(v5603)
   t68 = zext<?>(v5611)
   t69 = zext<?>(v5614)
   t70 = zext<?>(v5622)
   t71 = zext<?>(v5630)
   t72 = zext<?>(v5640)
   t73 = zext<?>(v5643)
   t74 = zext<?>(v5651)
   t75 = zext<?>(v5659)
   t76 = zext<?>(v5662)
   t77 = zext<?>(v5674)
   t78 = zext<?>(v5682)
   t79 = zext<?>(v5690)
   t80 = zext<?>(v5693)
   t81 = zext<?>(v5701)
   t82 = zext<?>(v5704)
   t83 = zext<?>(v5712)
   t84 = zext<?>(v5720)
   t85 = zext<?>(v5723)
   t86 = zext<?>(v5731)
   t87 = zext<?>(v5739)
   t88 = zext<?>(v5747)
   t89 = zext<?>(v5755)
   t90 = zext<?>(v5758)
   t91 = zext<?>(v5766)
   t92 = zext<?>(v5769)
   t93 = zext<?>(v5777)
   t94 = zext<?>(v5813)
   t95 = zext<?>(v5823)
   t96 = zext<?>(v5864)
   t97 = zext<?>(v5872)
   t98 = zext<?>(v5880)
   t99 = zext<?>(v5899)
  t100 = zext<?>(v5902)
  t101 = zext<?>(v5910)
  t102 = zext<?>(v5918)
  t103 = zext<?>(v5921)
  t104 = zext<?>(v5929)
  t105 = zext<?>(v5937)
  t106 = zext<?>(v5963)
  t107 = zext<?>(v5971)
  t108 = zext<?>(v5979)
  t109 = zext<?>(v5989)
  t110 = zext<?>(v5999)
  t111 = zext<?>(v6007)
  t112 = zext<?>(v6148)
  t113 = zext<?>(v6156)
  t114 = zext<?>(v6164)
  t115 = (v6183 ^ v6179)
  t116 = (v6185 * v6179)
  t117 = (v6196 >> 0x3c)
  t118 = (v6205 >> 0x20)
  t119 = (v6207 >> (zext<64>(extract<7:0>(v6198)) & 0x3f))
  t120 = (v6223 ^ v6221)
  t121 = (v6227 * v6221)
  t122 = (v6238 >> 0x3c)
  t123 = (v6247 >> 0x20)
  t124 = (v6249 >> (zext<64>(extract<7:0>(v6240)) & 0x3f))
  t125 = (v6214 ^ v6192)
  t126 = (v6263 * v6179)
  t127 = (v6256 ^ v6234)
  t128 = (v6274 * v6221)
  t129 = (v6281 ^ v6270)
  t130 = (v6292 + v6285)
  t131 = (v6304 ^ v6302)
  t132 = (v6306 * v6302)
  t133 = (v6317 >> 0x3c)
  t134 = (v6326 >> 0x20)
  t135 = (v6328 >> (zext<64>(extract<7:0>(v6319)) & 0x3f))
  t136 = (v6335 ^ v6313)
  t137 = (v6342 * v6302)
  t138 = (v6349 ^ v6270)
  t139 = (v6360 ^ v6353)
  t140 = (v6371 ^ v6369)
  t141 = (v6373 * v6369)
  t142 = (v6384 >> 0x3c)
  t143 = (v6393 >> 0x20)
  t144 = (v6395 >> (zext<64>(extract<7:0>(v6386)) & 0x3f))
  t145 = (v6402 ^ v6380)
  t146 = (v6409 * v6369)
  t147 = (v6416 ^ v6270)
  t148 = (v6427 ^ v6420)
  t149 = (v6429 | v6362)
  t150 = concat(0x0, ((v6448 == 1) ? 0x1 : 0x0))
  t151 = (v6454 ^ v6452)
  t152 = (v6456 * v6452)
  t153 = (v6467 >> 0x3c)
  t154 = (v6476 >> 0x20)
  t155 = (v6478 >> (zext<64>(extract<7:0>(v6469)) & 0x3f))
  t156 = (v6485 ^ v6463)
  t157 = (v6492 * v6452)
  t158 = (v6499 ^ v6270)
  t159 = concat(0x0, ((v6525 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v6529)
  t161 = (v6530 * v6294)
  t162 = (v6784 - v6537)
  t163 = (v6786 + v6794)
  t164 = (v7017 + v6537)
  t165 = (v6537 + v6804)
  t166 = (v7010 - v7038)
  t167 = (v7096 + v7046)
  t168 = (v7446 - v7438)
  t169 = (v7456 + v7448)
  t170 = (v7470 - v7438)
  t171 = (v7585 - v7438)
  t172 = (v7595 - v7581)
  t173 = (v7611 + v7603)
  t174 = (v8016 - v7438)
  t175 = (v8026 - v7581)
  t176 = (v8034 - v7745)
  t177 = (v8050 + v8042)
  t178 = (v8060 + v7019)
  t179 = (v8078 + v7581)
  t180 = (v8086 + v7745)
  t181 = (v8094 + v8106)
  t182 = (v8320 - v8305)
  t183 = (v8336 + v8328)
  t184 = (v8261 - v8305)
  t185 = (v8354 + v8364)
  t186 = (v8346 - v8364)
  t187 = (v8338 - v8364)
  t188 = zext<?>(v8415)
  t189 = zext<?>(v8418)
  t190 = (v8368 + v8392)
  t191 = (v8384 - v8392)
  t192 = zext<?>(v8442)
  t193 = zext<?>(v8469)
  t194 = zext<?>(v8477)
  t195 = zext<?>(v8504)
  t196 = zext<?>(v8512)
  t197 = zext<?>(v8524)
  t198 = (v8548 * v8525)
  t199 = (v8550 - v8682)
  t200 = (v8682 + v8692)
  t201 = (v8709 - v8696)
  t202 = (v8674 + v8711)
  t203 = (v8731 * v8682)
  t204 = (v8733 - v8737)
  t205 = -(v8737)
  t206 = (v8761 - v8682)
  t207 = (v8917 - v8929)
  t208 = (v9218 + v9214)
  t209 = (v9244 - v8929)
  t210 = (v9252 + v8929)
  t211 = (v9260 - v9278)
  t212 = (v9268 + v9278)
  t213 = (v9323 ^ v9350)
  t214 = (v9359 - v9352)
  t215 = (v9352 + v9371)
  t216 = (v9385 - v9375)
  t217 = (v9342 + v9387)
  t218 = (v9405 - v9375)
  t219 = (v9415 - v9411)
  t220 = (v9431 + v9423)
  t221 = (v9383 + v9411)
  t222 = (v9361 - v9441)
  t223 = (v9411 + v9375)
  t224 = (v9449 - v9465)
  t225 = (v9457 + v9465)
  t226 = (v9499 - v9550)
  t227 = concat(extract<63:8>(v9491), 0x0)
  t228 = (v10145 * v10147)
  t229 = (v10169 - v10165)
  t230 = (v10155 - v10165)
  t231 = (v10351 + v10187)
  t232 = (v10359 - v10187)
  t233 = (v10525 + v7019)
  t234 = (v10618 + v8116)
  t235 = (v10634 + v10626)
  t236 = (v10894 * v10749)
  t237 = (v10907 & v10905)
  t238 = (v10920 ^ v10918)
  t239 = (v10924 * v10918)
  t240 = (v10935 >> 0x3c)
  t241 = (v10944 >> 0x20)
  t242 = (v10946 >> (zext<64>(extract<7:0>(v10937)) & 0x3f))
  t243 = (v10953 ^ v10931)
  t244 = (v10960 * v10918)
  t245 = (v10973 ^ v10971)
  t246 = (v10975 * v10971)
  t247 = (v10986 >> 0x3c)
  t248 = (v10995 >> 0x20)
  t249 = (v10997 >> (zext<64>(extract<7:0>(v10988)) & 0x3f))
  t250 = (v11004 ^ v10982)
  t251 = (v11011 * v10971)
  t252 = (v11018 ^ v10967)
  t253 = (v11029 ^ v11022)
  t254 = (v11051 ^ v11038)
  t255 = (v11053 * v11038)
  t256 = (v11064 >> 0x3c)
  t257 = (v11073 >> 0x20)
  t258 = (v11075 >> (zext<64>(extract<7:0>(v11066)) & 0x3f))
  t259 = (v11082 ^ v11060)
  t260 = (v11089 * v11038)
  t261 = (v11096 ^ v10967)
  t262 = (v11118 ^ v11100)
  t263 = (v11120 | v11031)
  t264 = concat(0x0, ((v11139 == 1) ? 0x1 : 0x0))
  t265 = (v11156 ^ v11154)
  t266 = (v11158 * v11154)
  t267 = (v11169 >> 0x3c)
  t268 = (v11178 >> 0x20)
  t269 = (v11180 >> (zext<64>(extract<7:0>(v11171)) & 0x3f))
  t270 = (v11187 ^ v11165)
  t271 = (v11194 * v11154)
  t272 = (v11201 ^ v10967)
  t273 = (v11212 ^ v11205)
  t274 = concat(0x0, ((v11219 == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v11236)
  t276 = (v11261 ^ v11257)
  t277 = (v11263 * v11257)
  t278 = (v11274 >> 0x3c)
  t279 = (v11283 >> 0x20)
  t280 = (v11285 >> (zext<64>(extract<7:0>(v11276)) & 0x3f))
  t281 = (v11301 ^ v11299)
  t282 = (v11303 * v11299)
  t283 = (v11314 >> 0x3c)
  t284 = (v11323 >> 0x20)
  t285 = (v11325 >> (zext<64>(extract<7:0>(v11316)) & 0x3f))
  t286 = (v11292 ^ v11270)
  t287 = (v11339 * v11257)
  t288 = (v11332 ^ v11310)
  t289 = (v11350 * v11299)
  t290 = (v11346 ^ v11357)
  t291 = (v11368 + v11361)
  t292 = (v11391 ^ v11389)
  t293 = (v11393 * v11389)
  t294 = (v11404 >> 0x3c)
  t295 = (v11413 >> 0x20)
  t296 = (v11415 >> (zext<64>(extract<7:0>(v11406)) & 0x3f))
  t297 = (v11422 ^ v11400)
  t298 = (v11429 * v11389)
  t299 = (v11436 ^ v11357)
  t300 = (v11447 ^ v11440)
  t301 = (v11458 ^ v11456)
  t302 = (v11473 * v11456)
  t303 = (v11484 >> 0x3c)
  t304 = (v11493 >> 0x20)
  t305 = (v11495 >> (zext<64>(extract<7:0>(v11486)) & 0x3f))
  t306 = (v11502 ^ v11480)
  t307 = (v11509 * v11456)
  t308 = (v11516 ^ v11357)
  t309 = (v11527 ^ v11520)
  t310 = (v11529 | v11449)
  t311 = concat(0x0, ((v11548 == 1) ? 0x1 : 0x0))
  t312 = (v11561 ^ v11559)
  t313 = (v11563 * v11559)
  t314 = (v11574 >> 0x3c)
  t315 = (v11583 >> 0x20)
  t316 = (v11585 >> (zext<64>(extract<7:0>(v11576)) & 0x3f))
  t317 = (v11592 ^ v11570)
  t318 = (v11599 * v11559)
  t319 = (v11606 ^ v11357)
  t320 = concat(0x0, ((v11632 == 1) ? 0x1 : 0x0))
  t321 = (v11649 * v11244)
  t322 = (v11651 + v2234)
  t323 = zext<?>(v12561)
  t324 = zext<?>(v12566)
  t325 = (v12585 * v12567)
  t326 = (v11791 + v12587)
  t327 = (v12681 & v12677)
  t328 = (0x20 + v12679)
  t329 = (v12690 & v12677)
  t330 = (v12679 >> 0x29)
  t331 = zext<?>(v12725)
  t332 = zext<?>(v12728)
  t333 = (v12692 + v12632)
  t334 = (v12729 << 0x29)
  t335 = (v12737 + v12745)
  t336 = (v12752 - v11851)
  t337 = (v13173 - v13175)
  t338 = (v13204 - v13202)
  t339 = (v13206 * v13214)
  t340 = (v13216 + v13202)
  t341 = (v13200 - v13220)
  t342 = (0x8 + v13175)
  t343 = (v13264 & v12677)
  t344 = zext<?>(v13281)
  t345 = (v13282 << 0x29)
  t346 = (v13290 | v13266)
  t347 = (v13202 - v13297)
  t348 = (v13297 - v13236)
  t349 = (v13622 + v13618)
  t350 = (v13640 ^ v13638)
  t351 = (v13642 * v13638)
  t352 = (v13653 >> 0x3c)
  t353 = (v13662 >> 0x20)
  t354 = (v13664 >> (zext<64>(extract<7:0>(v13655)) & 0x3f))
  t355 = (v13671 ^ v13649)
  t356 = (v13678 * v13638)
  t357 = (v13685 ^ v10967)
  t358 = (v13689 - v13696)
  t359 = (v13748 + v13698)
  t360 = (v13750 * v13214)
  t361 = (v13696 + v13832)
  t362 = (v13873 - v13858)
  t363 = (v14145 - v12587)
  t364 = (v14184 - v14171)
  t365 = (v14194 + v14186)
  t366 = (v14244 - v14236)
  t367 = (v14258 ^ v14254)
  t368 = (v14260 * v14254)
  t369 = (v14271 >> 0x3c)
  t370 = (v14280 >> 0x20)
  t371 = (v14282 >> (zext<64>(extract<7:0>(v14273)) & 0x3f))
  t372 = (v14298 ^ v14296)
  t373 = (v14300 * v14296)
  t374 = (v14311 >> 0x3c)
  t375 = (v14320 >> 0x20)
  t376 = (v14322 >> (zext<64>(extract<7:0>(v14313)) & 0x3f))
  t377 = (v14289 ^ v14267)
  t378 = (v14336 * v14254)
  t379 = (v14329 ^ v14307)
  t380 = (v14347 * v14296)
  t381 = (v14343 ^ v14354)
  t382 = concat(0x9926cac74ddb4e, ((v14399 == 1) ? 0x1 : 0x0))
  t383 = (v14409 ^ v14407)
  t384 = (v14411 * v14407)
  t385 = (v14422 >> 0x3c)
  t386 = (v14431 >> 0x20)
  t387 = (v14433 >> (zext<64>(extract<7:0>(v14424)) & 0x3f))
  t388 = (v14440 ^ v14418)
  t389 = (v14447 * v14407)
  t390 = (v14454 ^ v14354)
  t391 = concat(extract<63:8>(v14267), ((v14473 == 1) ? 0x1 : 0x0))
  t392 = (v14483 ^ v14481)
  t393 = (v14485 * v14481)
  t394 = (v14496 >> 0x3c)
  t395 = (v14505 >> 0x20)
  t396 = (v14507 >> (zext<64>(extract<7:0>(v14498)) & 0x3f))
  t397 = (v14514 ^ v14492)
  t398 = (v14521 * v14481)
  t399 = (v14528 ^ v14354)
  t400 = concat(0x0, ((v14547 == 1) ? 0x1 : 0x0))
  t401 = (v14563 ^ v14561)
  t402 = (v14565 * v14561)
  t403 = (v14576 >> 0x3c)
  t404 = (v14585 >> 0x20)
  t405 = (v14587 >> (zext<64>(extract<7:0>(v14578)) & 0x3f))
  t406 = (v14594 ^ v14572)
  t407 = (v14614 * v14561)
  t408 = (v14621 ^ v14354)
  t409 = (v14625 - v14632)
  t410 = (v14653 - v14655)
  t411 = (v14681 + v14673)
  t412 = (v14742 - v14632)
  t413 = (v14768 - v14655)
  t414 = concat(extract<63:8>(v14267), (((v14473 == 1) ? 0x1 : 0x0) & ((v14399 == 1) ? 0x1 : 0x0)))
  t415 = concat(extract<63:8>(v14267), ((((v14473 == 1) ? 0x1 : 0x0) & ((v14399 == 1) ? 0x1 : 0x0)) & ((v14547 == 1) ? 0x1 : 0x0)))
  t416 = zext<?>(v14801)
  t417 = (v14835 + v14827)
  t418 = (v14845 + v12602)
  t419 = (v14926 * v14256)
  t420 = (v14934 * v14256)
  t421 = (v14944 * v14942)
  t422 = (v14946 + v14928)
  t423 = (v14936 * v14924)
  t424 = (v14962 * v14940)
  t425 = (v14987 >> 0x32)
  t426 = (v14964 + v14989)
  t427 = (v14996 + v14958)
  t428 = (v15012 * v14940)
  t429 = (v15014 + v14958)
  t430 = (v15178 - v14989)
  t431 = (v15219 - v14989)
  t432 = (v14989 + v15215)
  t433 = (v15221 - v15215)
  t434 = (v15180 - v15215)
  t435 = (v15336 * v15338)
  t436 = (v15357 * v15355)
  t437 = (v15363 * v15338)
  t438 = (v15309 + v15359)
  t439 = (v15374 * v14932)
  t440 = (v15359 - v15382)
  t441 = (v15328 + v15386)
  t442 = (v15370 - v15382)
  t443 = (v15934 + v15714)
  t444 = (v15382 + v15340)
  t445 = (v16024 * v16026)
  t446 = (v16034 * v16032)
  t447 = (v16040 * v16026)
  t448 = (v16036 + v16051)
  t449 = (v16053 * v16055)
  t450 = (v16036 - v16057)
  t451 = (v16016 + v16061)
  t452 = (v16047 - v16057)
  t453 = (v16108 + v16061)
  t454 = (v16146 + v16138)
  t455 = (v16208 + v16158)
  t456 = (v16057 + v16028)
  t457 = (v16272 & v16270)
  t458 = (v16281 - v16274)
  t459 = (v16297 - v16274)
  t460 = (v16293 + v16274)
  t461 = (v16299 - v16293)
  t462 = (v16283 - v16293)
  t463 = (v16511 * v16483)
  t464 = (v16513 + v15148)
  t465 = (v16489 * v16483)
  t466 = (v16557 * v16483)
  t467 = concat(0x58bb7bb5525aa3, ((v14473 == 1) ? 0x1 : 0x0))
  t468 = concat(0x58bb7bb5525aa3, (((v14473 == 1) ? 0x1 : 0x0) & ((v14547 == 1) ? 0x1 : 0x0)))
  t469 = concat(0x58bb7bb5525aa3, ((((v14473 == 1) ? 0x1 : 0x0) & ((v14547 == 1) ? 0x1 : 0x0)) & ((v14399 == 1) ? 0x1 : 0x0)))
  t470 = zext<?>(v16679)
  t471 = zext<?>(v16762)
  t472 = concat(extract<63:8>(v16763), (((v11632 == 1) ? 0x1 : 0x0) & v11556))
  t473 = (v16779 | v11134)
  t474 = (0x23db6 + (v16788 + v16790))
  t475 = concat(0x0, ((v16786 == 0) ? 0x1 : 0x0))
  t476 = zext<?>(v16899)
  t477 = zext<?>(v16902)
  t478 = (v16972 + v14152)
  t479 = (v16996 + v16988)
  t480 = (v17030 + v17028)
  t481 = (v17056 + v17048)
  t482 = (v17089 * v11237)
  t483 = (v17095 + v17091)
  t484 = (v17109 + v17117)
  t485 = (v17133 + v17125)
  t486 = (v17117 + v17147)
  t487 = (v17167 + v17175)
  t488 = (v17229 + v17221)
  t489 = (v17231 + v16792)
  t490 = concat(extract<63:8>(v17287), 0x0)
  t491 = extract<63:56>(v2059)
  t492 = extract<55:48>(v2059)
  t493 = extract<47:40>(v2059)
  t494 = extract<39:32>(v2059)
  t495 = extract<31:24>(v2059)
  t496 = extract<23:16>(v2059)
  t497 = extract<15:8>(v2059)
  t498 = extract<63:56>(v2050)
  t499 = extract<55:48>(v2050)
  t500 = extract<47:40>(v2050)
  t501 = extract<39:32>(v2050)
  t502 = extract<31:24>(v2050)
  t503 = extract<23:16>(v2050)
  t504 = extract<15:8>(v2050)
  t505 = extract<63:56>(v2056)
  t506 = extract<55:48>(v2056)
  t507 = extract<47:40>(v2056)
  t508 = extract<39:32>(v2056)
  t509 = extract<31:24>(v2056)
  t510 = extract<23:16>(v2056)
  t511 = extract<15:8>(v2056)
  t512 = extract<63:56>(v2048)
  t513 = extract<55:48>(v2048)
  t514 = extract<47:40>(v2048)
  t515 = extract<39:32>(v2048)
  t516 = extract<31:24>(v2048)
  t517 = extract<23:16>(v2048)
  t518 = extract<15:8>(v2048)
  t519 = extract<63:56>(v2049)
  t520 = extract<55:48>(v2049)
  t521 = extract<47:40>(v2049)
  t522 = extract<39:32>(v2049)
  t523 = extract<31:24>(v2049)
  t524 = extract<23:16>(v2049)
  t525 = extract<15:8>(v2049)
  t526 = extract<63:56>(v2055)
  t527 = extract<55:48>(v2055)
  t528 = extract<47:40>(v2055)
  t529 = extract<39:32>(v2055)
  t530 = extract<31:24>(v2055)
  t531 = extract<23:16>(v2055)
  t532 = extract<15:8>(v2055)
  t533 = extract<63:56>(v2054)
  t534 = extract<55:48>(v2054)
  t535 = extract<47:40>(v2054)
  t536 = extract<39:32>(v2054)
  t537 = extract<31:24>(v2054)
  t538 = extract<23:16>(v2054)
  t539 = extract<15:8>(v2054)
  t540 = extract<63:56>(v2051)
  t541 = extract<55:48>(v2051)
  t542 = extract<47:40>(v2051)
  t543 = extract<39:32>(v2051)
  t544 = extract<31:24>(v2051)
  t545 = extract<23:16>(v2051)
  t546 = extract<15:8>(v2051)
  t547 = extract<63:56>(v2247)
  t548 = extract<55:48>(v2247)
  t549 = extract<47:40>(v2247)
  t550 = extract<39:32>(v2247)
  t551 = extract<31:24>(v2247)
  t552 = extract<23:16>(v2247)
  t553 = extract<15:8>(v2247)
  t554 = extract<63:56>(v2058)
  t555 = extract<55:48>(v2058)
  t556 = extract<47:40>(v2058)
  t557 = extract<39:32>(v2058)
  t558 = extract<31:24>(v2058)
  t559 = extract<23:16>(v2058)
  t560 = extract<15:8>(v2058)
  t561 = extract<63:56>(v2053)
  t562 = extract<55:48>(v2053)
  t563 = extract<47:40>(v2053)
  t564 = extract<39:32>(v2053)
  t565 = extract<31:24>(v2053)
  t566 = extract<23:16>(v2053)
  t567 = extract<15:8>(v2053)
  t568 = extract<63:56>(v2057)
  t569 = extract<55:48>(v2057)
  t570 = extract<47:40>(v2057)
  t571 = extract<39:32>(v2057)
  t572 = extract<31:24>(v2057)
  t573 = extract<23:16>(v2057)
  t574 = extract<15:8>(v2057)
  t575 = extract<63:56>(v2942)
  t576 = extract<55:48>(v2942)
  t577 = extract<47:40>(v2942)
  t578 = extract<39:32>(v2942)
  t579 = extract<31:24>(v2942)
  t580 = extract<23:16>(v2942)
  t581 = extract<15:8>(v2942)
  t582 = extract<63:56>(v2959)
  t583 = extract<55:48>(v2959)
  t584 = extract<47:40>(v2959)
  t585 = extract<39:32>(v2959)
  t586 = extract<31:24>(v2959)
  t587 = extract<23:16>(v2959)
  t588 = extract<15:8>(v2959)
  t589 = extract<63:56>(v2986)
  t590 = extract<55:48>(v2986)
  t591 = extract<47:40>(v2986)
  t592 = extract<39:32>(v2986)
  t593 = extract<31:24>(v2986)
  t594 = extract<23:16>(v2986)
  t595 = extract<15:8>(v2986)
  t596 = (v2979 - v2959)
  t597 = extract<31:0>(v2986)
  t598 = (v3012 + zext<?>(v3006))
  t599 = extract<63:56>(v3432)
  t600 = extract<55:48>(v3432)
  t601 = extract<47:40>(v3432)
  t602 = extract<39:32>(v3432)
  t603 = extract<31:24>(v3432)
  t604 = extract<23:16>(v3432)
  t605 = extract<15:8>(v3432)
  t606 = extract<63:56>(v3458)
  t607 = extract<55:48>(v3458)
  t608 = extract<47:40>(v3458)
  t609 = extract<39:32>(v3458)
  t610 = extract<31:24>(v3458)
  t611 = extract<23:16>(v3458)
  t612 = extract<15:8>(v3458)
  t613 = extract<63:56>(v3471)
  t614 = extract<55:48>(v3471)
  t615 = extract<47:40>(v3471)
  t616 = extract<39:32>(v3471)
  t617 = extract<31:24>(v3471)
  t618 = extract<23:16>(v3471)
  t619 = extract<15:8>(v3471)
  t620 = extract<63:56>(v3484)
  t621 = extract<55:48>(v3484)
  t622 = extract<47:40>(v3484)
  t623 = extract<39:32>(v3484)
  t624 = extract<31:24>(v3484)
  t625 = extract<23:16>(v3484)
  t626 = extract<15:8>(v3484)
  t627 = extract<63:56>(v3497)
  t628 = extract<55:48>(v3497)
  t629 = extract<47:40>(v3497)
  t630 = extract<39:32>(v3497)
  t631 = extract<31:24>(v3497)
  t632 = extract<23:16>(v3497)
  t633 = extract<15:8>(v3497)
  t634 = extract<63:56>(v3510)
  t635 = extract<55:48>(v3510)
  t636 = extract<47:40>(v3510)
  t637 = extract<39:32>(v3510)
  t638 = extract<31:24>(v3510)
  t639 = extract<23:16>(v3510)
  t640 = extract<15:8>(v3510)
  t641 = extract<63:56>(v3536)
  t642 = extract<55:48>(v3536)
  t643 = extract<47:40>(v3536)
  t644 = extract<39:32>(v3536)
  t645 = extract<31:24>(v3536)
  t646 = extract<23:16>(v3536)
  t647 = extract<15:8>(v3536)
  t648 = extract<63:56>(v3549)
  t649 = extract<55:48>(v3549)
  t650 = extract<47:40>(v3549)
  t651 = extract<39:32>(v3549)
  t652 = extract<31:24>(v3549)
  t653 = extract<23:16>(v3549)
  t654 = extract<15:8>(v3549)
  t655 = extract<63:56>(v3562)
  t656 = extract<55:48>(v3562)
  t657 = extract<47:40>(v3562)
  t658 = extract<39:32>(v3562)
  t659 = extract<31:24>(v3562)
  t660 = extract<23:16>(v3562)
  t661 = extract<15:8>(v3562)
  t662 = (v4494 - v2959)
  t663 = (extract<31:0>(v4509) + zext<?>(v4503))
  t664 = extract<63:56>(v5219)
  t665 = extract<55:48>(v5219)
  t666 = extract<47:40>(v5219)
  t667 = extract<39:32>(v5219)
  t668 = extract<31:24>(v5219)
  t669 = extract<23:16>(v5219)
  t670 = extract<15:8>(v5219)
  t671 = extract<31:0>(v5204)
  t672 = (v5237 >> 0x1)
  t673 = (v5240 ^ extract<31:0>(v5210))
  t674 = (v5248 ^ extract<31:0>(v5219))
  t675 = extract<31:0>(v5266)
  t676 = extract<63:56>(v5266)
  t677 = extract<55:48>(v5266)
  t678 = extract<47:40>(v5266)
  t679 = extract<39:32>(v5266)
  t680 = extract<31:24>(v5266)
  t681 = extract<23:16>(v5266)
  t682 = extract<15:8>(v5266)
  t683 = (v5282 ^ extract<31:0>(v5204))
  t684 = extract<63:56>(v5275)
  t685 = extract<55:48>(v5275)
  t686 = extract<47:40>(v5275)
  t687 = extract<39:32>(v5275)
  t688 = extract<31:24>(v5275)
  t689 = extract<23:16>(v5275)
  t690 = extract<15:8>(v5275)
  t691 = (extract<7:0>(v5298) ^ extract<7:0>(v5275))
  t692 = zext<?>(v5326)
  t693 = (v5327 << 0x4)
  t694 = (v5330 ^ v5256)
  t695 = (v5346 ^ extract<31:0>(v5313))
  t696 = (extract<7:0>(v5349) ^ extract<7:0>(v5285))
  t697 = zext<?>(v5364)
  t698 = extract<31:24>(v5365)
  t699 = extract<23:16>(v5365)
  t700 = extract<15:8>(v5365)
  t701 = (v5365 << 0x4)
  t702 = (v5375 ^ v5256)
  t703 = (v5338 & 0x7ff)
  t704 = (v5492 >> 0xc)
  t705 = (v5503 >> 0x7)
  t706 = (v5506 ^ v5495)
  t707 = (v5522 >> 0x1d)
  t708 = (v5525 ^ v5514)
  t709 = (v5550 >> 0x18)
  t710 = extract<7:0>(v5543)
  t711 = zext<?>(v5561)
  t712 = (v5553 ^ v5562)
  t713 = (v5565 ^ v5533)
  t714 = (v5581 >> 0x10)
  t715 = (v5584 & 0x7)
  t716 = extract<31:0>((v5204 + v5204))
  t717 = (v5600 ^ v5592)
  t718 = (v5611 << 0x6)
  t719 = (v5614 ^ v5603)
  t720 = (v5622 ^ v5573)
  t721 = extract<31:0>(v5638)
  t722 = (v5640 >> 0x6)
  t723 = (v5643 ^ extract<31:0>(v5543))
  t724 = (v5659 >> 0xa)
  t725 = (v5662 & 0x1ff)
  t726 = (v5674 ^ v5651)
  t727 = (v5690 >> 0x17)
  t728 = (v5701 >> 0x1c)
  t729 = (v5704 ^ v5693)
  t730 = (v5720 >> 0xf)
  t731 = (v5723 & 0xf)
  t732 = (v5731 ^ v5712)
  t733 = (v5739 ^ v5682)
  t734 = (v5755 << 0x7)
  t735 = extract<31:0>((v5204 * 0x4))
  t736 = (v5766 ^ v5758)
  t737 = (v5769 ^ v5747)
  t738 = (v5630 & 0x7ff)
  t739 = (0x7ff & v5630)
  t740 = (v5630 << 0xb)
  t741 = (v5872 | v5438)
  t742 = extract<63:56>(v5638)
  t743 = extract<55:48>(v5638)
  t744 = extract<47:40>(v5638)
  t745 = extract<39:32>(v5638)
  t746 = extract<31:24>(v5638)
  t747 = extract<23:16>(v5638)
  t748 = extract<15:8>(v5638)
  t749 = (v5899 >> 0x9)
  t750 = (v5902 ^ extract<31:0>(v5266))
  t751 = (v5918 >> 0x16)
  t752 = (v5921 ^ extract<31:0>(v5275))
  t753 = (v5929 ^ v5910)
  t754 = (v5693 ^ v5662)
  t755 = (extract<31:0>(v5210) ^ extract<31:0>(v5219))
  t756 = (v5971 ^ v5963)
  t757 = (v5979 & 0x1ff)
  t758 = (v5365 << 0x9)
  t759 = (v5989 | v5999)
  t760 = (v6007 << 0x16)
  t761 = (v5880 & 0x3fffff)
  t762 = (v6156 | v6148)
  t763 = extract<31:24>(v6164)
  t764 = extract<23:16>(v6164)
  t765 = extract<15:8>(v6164)
  t766 = extract<7:0>(v6164)
  t767 = (v6503 - v6510)
  t768 = (extract<31:0>(v6527) & extract<31:0>(v6450))
  t769 = extract<63:56>(v6804)
  t770 = extract<55:48>(v6804)
  t771 = extract<47:40>(v6804)
  t772 = extract<39:32>(v6804)
  t773 = extract<31:24>(v6804)
  t774 = extract<23:16>(v6804)
  t775 = extract<15:8>(v6804)
  t776 = extract<63:56>(v7019)
  t777 = extract<55:48>(v7019)
  t778 = extract<47:40>(v7019)
  t779 = extract<39:32>(v7019)
  t780 = extract<31:24>(v7019)
  t781 = extract<23:16>(v7019)
  t782 = extract<15:8>(v7019)
  t783 = extract<63:56>(v8116)
  t784 = extract<55:48>(v8116)
  t785 = extract<47:40>(v8116)
  t786 = extract<39:32>(v8116)
  t787 = extract<31:24>(v8116)
  t788 = extract<23:16>(v8116)
  t789 = extract<15:8>(v8116)
  t790 = extract<63:56>(v8231)
  t791 = extract<55:48>(v8231)
  t792 = extract<47:40>(v8231)
  t793 = extract<39:32>(v8231)
  t794 = extract<31:24>(v8231)
  t795 = extract<23:16>(v8231)
  t796 = extract<15:8>(v8231)
  t797 = extract<31:0>(v8413)
  t798 = (v8415 << 0xd)
  t799 = (v8418 ^ extract<31:0>(v8413))
  t800 = (v8442 >> 0x11)
  t801 = (v8469 ^ v8442)
  t802 = (v8477 << 0x5)
  t803 = (v8504 ^ v8477)
  t804 = extract<63:56>(v8529)
  t805 = extract<55:48>(v8529)
  t806 = extract<47:40>(v8529)
  t807 = extract<39:32>(v8529)
  t808 = extract<31:24>(v8529)
  t809 = extract<23:16>(v8529)
  t810 = extract<15:8>(v8529)
  t811 = extract<63:56>(v8696)
  t812 = extract<55:48>(v8696)
  t813 = extract<47:40>(v8696)
  t814 = extract<39:32>(v8696)
  t815 = extract<31:24>(v8696)
  t816 = extract<23:16>(v8696)
  t817 = extract<15:8>(v8696)
  t818 = extract<63:56>(v9571)
  t819 = extract<55:48>(v9571)
  t820 = extract<47:40>(v9571)
  t821 = extract<39:32>(v9571)
  t822 = extract<31:24>(v9571)
  t823 = extract<23:16>(v9571)
  t824 = extract<15:8>(v9571)
  t825 = extract<63:56>(v9584)
  t826 = extract<55:48>(v9584)
  t827 = extract<47:40>(v9584)
  t828 = extract<39:32>(v9584)
  t829 = extract<31:24>(v9584)
  t830 = extract<23:16>(v9584)
  t831 = extract<15:8>(v9584)
  t832 = extract<63:56>(v9597)
  t833 = extract<55:48>(v9597)
  t834 = extract<47:40>(v9597)
  t835 = extract<39:32>(v9597)
  t836 = extract<31:24>(v9597)
  t837 = extract<23:16>(v9597)
  t838 = extract<15:8>(v9597)
  t839 = extract<63:56>(v9304)
  t840 = extract<55:48>(v9304)
  t841 = extract<47:40>(v9304)
  t842 = extract<39:32>(v9304)
  t843 = extract<31:24>(v9304)
  t844 = extract<23:16>(v9304)
  t845 = extract<15:8>(v9304)
  t846 = extract<63:56>(v9491)
  t847 = extract<55:48>(v9491)
  t848 = extract<47:40>(v9491)
  t849 = extract<39:32>(v9491)
  t850 = extract<31:24>(v9491)
  t851 = extract<23:16>(v9491)
  t852 = extract<15:8>(v9491)
  t853 = extract<63:56>(v9519)
  t854 = extract<55:48>(v9519)
  t855 = extract<47:40>(v9519)
  t856 = extract<39:32>(v9519)
  t857 = extract<31:24>(v9519)
  t858 = extract<23:16>(v9519)
  t859 = extract<15:8>(v9519)
  t860 = extract<63:56>(v9683)
  t861 = extract<55:48>(v9683)
  t862 = extract<47:40>(v9683)
  t863 = extract<39:32>(v9683)
  t864 = extract<31:24>(v9683)
  t865 = extract<23:16>(v9683)
  t866 = extract<15:8>(v9683)
  t867 = extract<63:56>(v9718)
  t868 = extract<55:48>(v9718)
  t869 = extract<47:40>(v9718)
  t870 = extract<39:32>(v9718)
  t871 = extract<31:24>(v9718)
  t872 = extract<23:16>(v9718)
  t873 = extract<15:8>(v9718)
  t874 = extract<63:56>(v9788)
  t875 = extract<55:48>(v9788)
  t876 = extract<47:40>(v9788)
  t877 = extract<39:32>(v9788)
  t878 = extract<31:24>(v9788)
  t879 = extract<23:16>(v9788)
  t880 = extract<15:8>(v9788)
  t881 = extract<63:56>(v9823)
  t882 = extract<55:48>(v9823)
  t883 = extract<47:40>(v9823)
  t884 = extract<39:32>(v9823)
  t885 = extract<31:24>(v9823)
  t886 = extract<23:16>(v9823)
  t887 = extract<15:8>(v9823)
  t888 = extract<63:56>(v10387)
  t889 = extract<55:48>(v10387)
  t890 = extract<47:40>(v10387)
  t891 = extract<39:32>(v10387)
  t892 = extract<31:24>(v10387)
  t893 = extract<23:16>(v10387)
  t894 = extract<15:8>(v10387)
  t895 = extract<63:56>(v10533)
  t896 = extract<55:48>(v10533)
  t897 = extract<47:40>(v10533)
  t898 = extract<39:32>(v10533)
  t899 = extract<31:24>(v10533)
  t900 = extract<23:16>(v10533)
  t901 = extract<15:8>(v10533)
  t902 = extract<63:56>(v10654)
  t903 = extract<55:48>(v10654)
  t904 = extract<47:40>(v10654)
  t905 = extract<39:32>(v10654)
  t906 = extract<31:24>(v10654)
  t907 = extract<23:16>(v10654)
  t908 = extract<15:8>(v10654)
  t909 = extract<63:56>(v10749)
  t910 = extract<55:48>(v10749)
  t911 = extract<47:40>(v10749)
  t912 = extract<39:32>(v10749)
  t913 = extract<31:24>(v10749)
  t914 = extract<23:16>(v10749)
  t915 = extract<15:8>(v10749)
  t916 = extract<63:56>(v10922)
  t917 = extract<55:48>(v10922)
  t918 = extract<47:40>(v10922)
  t919 = extract<39:32>(v10922)
  t920 = extract<31:24>(v10922)
  t921 = extract<23:16>(v10922)
  t922 = extract<15:8>(v10922)
  t923 = extract<63:56>(v10967)
  t924 = extract<55:48>(v10967)
  t925 = extract<47:40>(v10967)
  t926 = extract<39:32>(v10967)
  t927 = extract<31:24>(v10967)
  t928 = extract<23:16>(v10967)
  t929 = extract<15:8>(v10967)
  t930 = extract<63:56>(v11134)
  t931 = extract<55:48>(v11134)
  t932 = extract<47:40>(v11134)
  t933 = extract<39:32>(v11134)
  t934 = extract<31:24>(v11134)
  t935 = extract<23:16>(v11134)
  t936 = extract<15:8>(v11134)
  t937 = extract<63:56>(v11214)
  t938 = extract<55:48>(v11214)
  t939 = extract<47:40>(v11214)
  t940 = extract<39:32>(v11214)
  t941 = extract<31:24>(v11214)
  t942 = extract<23:16>(v11214)
  t943 = extract<15:8>(v11214)
  t944 = (extract<31:0>(v11234) & extract<31:0>(v11152))
  t945 = extract<63:56>(v11237)
  t946 = extract<55:48>(v11237)
  t947 = extract<47:40>(v11237)
  t948 = extract<39:32>(v11237)
  t949 = extract<31:24>(v11236)
  t950 = extract<23:16>(v11236)
  t951 = extract<15:8>(v11236)
  t952 = extract<63:56>(v11370)
  t953 = extract<55:48>(v11370)
  t954 = extract<47:40>(v11370)
  t955 = extract<39:32>(v11370)
  t956 = extract<31:24>(v11370)
  t957 = extract<23:16>(v11370)
  t958 = extract<15:8>(v11370)
  t959 = extract<63:56>(v11259)
  t960 = extract<55:48>(v11259)
  t961 = extract<47:40>(v11259)
  t962 = extract<39:32>(v11259)
  t963 = extract<31:24>(v11259)
  t964 = extract<23:16>(v11259)
  t965 = extract<15:8>(v11259)
  t966 = ((v11548 == 1) ? 0x1 : 0x0)
  t967 = extract<31:0>(v11550)
  t968 = (v11610 - v11617)
  t969 = ((v11632 == 1) ? 0x1 : 0x0)
  t970 = extract<31:0>(v11640)
  t971 = extract<63:56>(v11655)
  t972 = extract<55:48>(v11655)
  t973 = extract<47:40>(v11655)
  t974 = extract<39:32>(v11655)
  t975 = extract<31:24>(v11655)
  t976 = extract<23:16>(v11655)
  t977 = extract<15:8>(v11655)
  t978 = extract<63:56>(v11674)
  t979 = extract<55:48>(v11674)
  t980 = extract<47:40>(v11674)
  t981 = extract<39:32>(v11674)
  t982 = extract<31:24>(v11674)
  t983 = extract<23:16>(v11674)
  t984 = extract<15:8>(v11674)
  t985 = extract<63:56>(v11687)
  t986 = extract<55:48>(v11687)
  t987 = extract<47:40>(v11687)
  t988 = extract<39:32>(v11687)
  t989 = extract<31:24>(v11687)
  t990 = extract<23:16>(v11687)
  t991 = extract<15:8>(v11687)
  t992 = extract<63:56>(v11700)
  t993 = extract<55:48>(v11700)
  t994 = extract<47:40>(v11700)
  t995 = extract<39:32>(v11700)
  t996 = extract<31:24>(v11700)
  t997 = extract<23:16>(v11700)
  t998 = extract<15:8>(v11700)
  t999 = extract<63:56>(v11713)
  t1000 = extract<55:48>(v11713)
  t1001 = extract<47:40>(v11713)
  t1002 = extract<39:32>(v11713)
  t1003 = extract<31:24>(v11713)
  t1004 = extract<23:16>(v11713)
  t1005 = extract<15:8>(v11713)
  t1006 = extract<63:56>(v11726)
  t1007 = extract<55:48>(v11726)
  t1008 = extract<47:40>(v11726)
  t1009 = extract<39:32>(v11726)
  t1010 = extract<31:24>(v11726)
  t1011 = extract<23:16>(v11726)
  t1012 = extract<15:8>(v11726)
  t1013 = extract<63:56>(v11739)
  t1014 = extract<55:48>(v11739)
  t1015 = extract<47:40>(v11739)
  t1016 = extract<39:32>(v11739)
  t1017 = extract<31:24>(v11739)
  t1018 = extract<23:16>(v11739)
  t1019 = extract<15:8>(v11739)
  t1020 = (v12561 & extract<31:0>(v11640))
  t1021 = extract<63:56>(v12567)
  t1022 = extract<55:48>(v12567)
  t1023 = extract<47:40>(v12567)
  t1024 = extract<39:32>(v12567)
  t1025 = extract<31:24>(v12566)
  t1026 = extract<23:16>(v12566)
  t1027 = extract<15:8>(v12566)
  t1028 = extract<63:56>(v12587)
  t1029 = extract<55:48>(v12587)
  t1030 = extract<47:40>(v12587)
  t1031 = extract<39:32>(v12587)
  t1032 = extract<31:24>(v12587)
  t1033 = extract<23:16>(v12587)
  t1034 = extract<15:8>(v12587)
  t1035 = extract<63:56>(v12602)
  t1036 = extract<55:48>(v12602)
  t1037 = extract<47:40>(v12602)
  t1038 = extract<39:32>(v12602)
  t1039 = extract<31:24>(v12602)
  t1040 = extract<23:16>(v12602)
  t1041 = extract<15:8>(v12602)
  t1042 = (v12692 - v12683)
  t1043 = extract<31:0>(v12699)
  t1044 = (v12725 + zext<?>(v12708))
  t1045 = extract<63:56>(v13220)
  t1046 = extract<55:48>(v13220)
  t1047 = extract<47:40>(v13220)
  t1048 = extract<39:32>(v13220)
  t1049 = extract<31:24>(v13220)
  t1050 = extract<23:16>(v13220)
  t1051 = extract<15:8>(v13220)
  t1052 = (v13266 - v12683)
  t1053 = (extract<31:0>(v12699) + zext<?>(v13275))
  t1054 = extract<63:56>(v13832)
  t1055 = extract<55:48>(v13832)
  t1056 = extract<47:40>(v13832)
  t1057 = extract<39:32>(v13832)
  t1058 = extract<31:24>(v13832)
  t1059 = extract<23:16>(v13832)
  t1060 = extract<15:8>(v13832)
  t1061 = extract<63:56>(v14152)
  t1062 = extract<55:48>(v14152)
  t1063 = extract<47:40>(v14152)
  t1064 = extract<39:32>(v14152)
  t1065 = extract<31:24>(v14152)
  t1066 = extract<23:16>(v14152)
  t1067 = extract<15:8>(v14152)
  t1068 = extract<63:56>(v14171)
  t1069 = extract<55:48>(v14171)
  t1070 = extract<47:40>(v14171)
  t1071 = extract<39:32>(v14171)
  t1072 = extract<31:24>(v14171)
  t1073 = extract<23:16>(v14171)
  t1074 = extract<15:8>(v14171)
  t1075 = (v14384 - v14391)
  t1076 = ((v14399 == 1) ? 0x1 : 0x0)
  t1077 = (v14458 - v14465)
  t1078 = ((v14473 == 1) ? 0x1 : 0x0)
  t1079 = (v14532 - v14539)
  t1080 = ((v14547 == 1) ? 0x1 : 0x0)
  t1081 = extract<63:56>(v14634)
  t1082 = extract<55:48>(v14634)
  t1083 = extract<47:40>(v14634)
  t1084 = extract<39:32>(v14634)
  t1085 = extract<31:24>(v14634)
  t1086 = extract<23:16>(v14634)
  t1087 = extract<15:8>(v14634)
  t1088 = extract<63:56>(v14749)
  t1089 = extract<55:48>(v14749)
  t1090 = extract<47:40>(v14749)
  t1091 = extract<39:32>(v14749)
  t1092 = extract<31:24>(v14749)
  t1093 = extract<23:16>(v14749)
  t1094 = extract<15:8>(v14749)
  t1095 = ((((v14473 == 1) ? 0x1 : 0x0) & ((v14399 == 1) ? 0x1 : 0x0)) & ((v14547 == 1) ? 0x1 : 0x0))
  t1096 = zext<?>(v14800)
  t1097 = extract<63:56>(v14905)
  t1098 = extract<55:48>(v14905)
  t1099 = extract<47:40>(v14905)
  t1100 = extract<39:32>(v14905)
  t1101 = extract<31:24>(v14905)
  t1102 = extract<23:16>(v14905)
  t1103 = extract<15:8>(v14905)
  t1104 = extract<63:56>(v15116)
  t1105 = extract<55:48>(v15116)
  t1106 = extract<47:40>(v15116)
  t1107 = extract<39:32>(v15116)
  t1108 = extract<31:24>(v15116)
  t1109 = extract<23:16>(v15116)
  t1110 = extract<15:8>(v15116)
  t1111 = extract<63:56>(v15279)
  t1112 = extract<55:48>(v15279)
  t1113 = extract<47:40>(v15279)
  t1114 = extract<39:32>(v15279)
  t1115 = extract<31:24>(v15279)
  t1116 = extract<23:16>(v15279)
  t1117 = extract<15:8>(v15279)
  t1118 = extract<63:56>(v15340)
  t1119 = extract<55:48>(v15340)
  t1120 = extract<47:40>(v15340)
  t1121 = extract<39:32>(v15340)
  t1122 = extract<31:24>(v15340)
  t1123 = extract<23:16>(v15340)
  t1124 = extract<15:8>(v15340)
  t1125 = extract<63:56>(v15984)
  t1126 = extract<55:48>(v15984)
  t1127 = extract<47:40>(v15984)
  t1128 = extract<39:32>(v15984)
  t1129 = extract<31:24>(v15984)
  t1130 = extract<23:16>(v15984)
  t1131 = extract<15:8>(v15984)
  t1132 = extract<63:56>(v16349)
  t1133 = extract<55:48>(v16349)
  t1134 = extract<47:40>(v16349)
  t1135 = extract<39:32>(v16349)
  t1136 = extract<31:24>(v16349)
  t1137 = extract<23:16>(v16349)
  t1138 = extract<15:8>(v16349)
  t1139 = ((((v14473 == 1) ? 0x1 : 0x0) & ((v14547 == 1) ? 0x1 : 0x0)) & ((v14399 == 1) ? 0x1 : 0x0))
  t1140 = zext<?>(v16678)
  t1141 = extract<63:56>(v16792)
  t1142 = extract<55:48>(v16792)
  t1143 = extract<47:40>(v16792)
  t1144 = extract<39:32>(v16792)
  t1145 = extract<31:24>(v16792)
  t1146 = extract<23:16>(v16792)
  t1147 = extract<15:8>(v16792)
  t1148 = extract<63:56>(v16807)
  t1149 = extract<55:48>(v16807)
  t1150 = extract<47:40>(v16807)
  t1151 = extract<39:32>(v16807)
  t1152 = extract<31:24>(v16807)
  t1153 = extract<23:16>(v16807)
  t1154 = extract<15:8>(v16807)
  t1155 = extract<63:56>(v16820)
  t1156 = extract<55:48>(v16820)
  t1157 = extract<47:40>(v16820)
  t1158 = extract<39:32>(v16820)
  t1159 = extract<31:24>(v16820)
  t1160 = extract<23:16>(v16820)
  t1161 = extract<15:8>(v16820)
  t1162 = extract<63:56>(v16833)
  t1163 = extract<55:48>(v16833)
  t1164 = extract<47:40>(v16833)
  t1165 = extract<39:32>(v16833)
  t1166 = extract<31:24>(v16833)
  t1167 = extract<23:16>(v16833)
  t1168 = extract<15:8>(v16833)
  t1169 = extract<63:56>(v16262)
  t1170 = extract<55:48>(v16262)
  t1171 = extract<47:40>(v16262)
  t1172 = extract<39:32>(v16262)
  t1173 = extract<31:24>(v16262)
  t1174 = extract<23:16>(v16262)
  t1175 = extract<15:8>(v16262)
  t1176 = extract<63:56>(v16857)
  t1177 = extract<55:48>(v16857)
  t1178 = extract<47:40>(v16857)
  t1179 = extract<39:32>(v16857)
  t1180 = extract<31:24>(v16857)
  t1181 = extract<23:16>(v16857)
  t1182 = extract<15:8>(v16857)
  t1183 = extract<63:56>(v16605)
  t1184 = extract<55:48>(v16605)
  t1185 = extract<47:40>(v16605)
  t1186 = extract<39:32>(v16605)
  t1187 = extract<31:24>(v16605)
  t1188 = extract<23:16>(v16605)
  t1189 = extract<15:8>(v16605)
  t1190 = (((v11632 == 1) ? 0x1 : 0x0) & v11556)
  t1191 = zext<?>(v16898)
  t1192 = (extract<31:0>(v16896) & v16899)
  t1193 = extract<63:56>(v17070)
  t1194 = extract<55:48>(v17070)
  t1195 = extract<47:40>(v17070)
  t1196 = extract<39:32>(v17070)
  t1197 = extract<31:24>(v17070)
  t1198 = extract<23:16>(v17070)
  t1199 = extract<15:8>(v17070)
  t1200 = extract<7:0>(v17287)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ac9ee8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180cc2f8e: mov rbp, rsp
    rbp = v2770;

    // 0x180cc2f98: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180cc2fa0: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180cc300f: mov r14, rcx
    r14 = v2870;

    // 0x180cc3027: imul rax, rsi
    rax = v2901;

    // 0x180cc304f: mov r9, rsi
    r9 = v2938;

    // 0x180cc3052: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x180cc3065: mov rsi, r8
    rsi = v2942;

    // 0x180cc3068: and rsi, r15
    rsi = t1;

    // 0x180cc306f: lea rdx, [r8 + 0x28]
    rdx = t2;

    // 0x180cc3073: and rdx, r15
    rdx = t3;

    // 0x180cc3076: shr r8, 0x23
    r8 = t4;

    // 0x180cc3081: mov esi, r8d
    rsi = t5;

    // 0x180cc3084: adc esi, 0
    rsi = t6;

    // 0x180cc3087: add rdx, rcx
    rdx = t7;

    // 0x180cc308a: shl rsi, 0x23
    rsi = t8;

    // 0x180cc308e: add rdx, r14
    rdx = t9;

    // 0x180cc3091: add rdx, rsi
    rdx = t10;

    // 0x180cc3094: sub rdx, rax
    rdx = t11;

    // 0x180cc309a: mov r8, rbx
    r8 = v2807;

    // 0x180cc30a0: imul rdx, r9
    rdx = v3055;

    // 0x180cc30a4: mov rbx, r9
    rbx = v2940;

    // 0x180cc30a7: add r11, rdx
    r11 = t12;

    // 0x180cc30aa: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180cc30b2: mov rdi, rsi
    rdi = v3095;

    // 0x180cc30ca: mov rax, rdi
    rax = v3099;

    // 0x180cc30d0: mov rcx, rax
    rcx = v3121;

    // 0x180cc30d9: mov rdx, rsi
    rdx = v3095;

    // 0x180cc30e0: mov rax, rsi
    rax = v3095;

    // 0x180cc310e: add rax, rcx
    rax = v3126;

    // 0x180cc311d: mov rdi, rax
    rdi = v3210;

    // 0x180cc3123: add rdi, rdi
    rdi = v3230;

    // 0x180cc3126: lea rcx, [rax + r9]
    rcx = v3226;

    // 0x180cc312a: mov r14, rcx
    r14 = v3245;

    // 0x180cc312d: sub rcx, rdi
    rcx = v3245;

    // 0x180cc3133: mov rdi, rax
    rdi = v3210;

    // 0x180cc3187: imul rax, rbx
    rax = v3389;

    // 0x180cc318e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180cc3199: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180cc31a2: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180cc31ae: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180cc31b7: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180cc31c6: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180cc31d5: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180cc31e4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180cc3202: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180cc3211: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180cc3220: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180cc324a: mov rcx, r10
    rcx = v2876;

    // 0x180cc325d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2853;

    // 0x180cc3261: imul rdx, rsi
    rdx = v3609;

    // 0x180cc328d: mov rcx, r10
    rcx = v2876;

    // 0x180cc32a0: imul rdx, rsi
    rdx = v3675;

    // 0x180cc32cc: mov rcx, r10
    rcx = v2876;

    // 0x180cc32df: imul rdx, rsi
    rdx = v3739;

    // 0x180cc330b: mov rcx, r10
    rcx = v2876;

    // 0x180cc331e: imul rdx, rsi
    rdx = v3803;

    // 0x180cc334a: mov rcx, r10
    rcx = v2876;

    // 0x180cc335d: imul rdx, rsi
    rdx = v3867;

    // 0x180cc3389: mov rcx, r10
    rcx = v2876;

    // 0x180cc339c: imul rdx, rsi
    rdx = v3931;

    // 0x180cc3405: imul rdx, rsi
    rdx = v4038;

    // 0x180cc3422: mov rdx, rbx
    rdx = v3085;

    // 0x180cc3429: imul rcx, rbx
    rcx = v4068;

    // 0x180cc3451: mov r8, qword ptr [rbp - 0x28]
    r8 = v3095;

    // 0x180cc3467: mov r9, rax
    r9 = v4119;

    // 0x180cc347a: mov r10, rcx
    r10 = v4136;

    // 0x180cc347d: mov r11, rcx
    r11 = v4136;

    // 0x180cc34a1: or r12, r9
    r12 = v4257;

    // 0x180cc34a7: mov r9, rax
    r9 = v4119;

    // 0x180cc34ae: mov rax, r11
    rax = v4191;

    // 0x180cc34ec: or r12, rsi
    r12 = v4370;

    // 0x180cc3536: sub r9, r12
    r9 = v4457;

    // 0x180cc3543: imul r9, rax
    r9 = v4459;

    // 0x180cc3547: imul r11, qword ptr [rbp - 0x10]
    r11 = v4440;

    // 0x180cc354c: mov rax, qword ptr [rbp - 0x58]
    rax = v2942;

    // 0x180cc3550: lea rdx, [rax + 8]
    rdx = t13;

    // 0x180cc355e: and rdx, rax
    rdx = t14;

    // 0x180cc3565: mov r14, qword ptr [rbp - 0x30]
    r14 = v2986;

    // 0x180cc3569: adc r14d, 0
    r14 = t15;

    // 0x180cc3577: mov r10, r8
    r10 = v4134;

    // 0x180cc357a: xor r10, r13
    r10 = v4520;

    // 0x180cc3581: mov rcx, r10
    rcx = v4531;

    // 0x180cc3588: mov rax, r10
    rax = v4531;

    // 0x180cc3592: shl r14, 0x23
    r14 = t16;

    // 0x180cc3596: or r14, rdx
    r14 = t17;

    // 0x180cc35aa: mov r10, r8
    r10 = v4134;

    // 0x180cc35ad: xor r10, rdx
    r10 = v4585;

    // 0x180cc35b4: mov rcx, r10
    rcx = v4596;

    // 0x180cc35bb: mov rdi, r10
    rdi = v4596;

    // 0x180cc35d9: mov r10, r8
    r10 = v4134;

    // 0x180cc35dc: mov rsi, r8
    rsi = v4134;

    // 0x180cc35df: xor r10, rdx
    r10 = v4643;

    // 0x180cc35e6: mov rcx, r10
    rcx = v4656;

    // 0x180cc35ed: mov r13, r10
    r13 = v4656;

    // 0x180cc3634: sub r10, r14
    r10 = t18;

    // 0x180cc363a: or rax, rcx
    rax = v4687;

    // 0x180cc364b: xor rsi, r8
    rsi = v4780;

    // 0x180cc3652: mov rcx, rsi
    rcx = v4789;

    // 0x180cc3659: mov rdx, rsi
    rdx = v4789;

    // 0x180cc3690: mov rcx, rax
    rcx = v4862;

    // 0x180cc3697: add r14, qword ptr [rbp - 0x50]
    r14 = t19;

    // 0x180cc369b: sub r14, r15
    r14 = t20;

    // 0x180cc369e: sub r14, r11
    r14 = t21;

    // 0x180cc36ab: add rax, r14
    rax = t22;

    // 0x180cc36ae: imul r10, rcx
    r10 = v4756;

    // 0x180cc36b2: add rax, r10
    rax = t23;

    // 0x180cc36bf: imul rax, qword ptr [rbp - 0x60]
    rax = v4920;

    // 0x180cc36c4: add r15, rax
    r15 = t24;

    // 0x180cc36d9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4136;

    // 0x180cc36e2: mov rdx, rcx
    rdx = v4958;

    // 0x180cc36e5: mov r8, rcx
    r8 = v4958;

    // 0x180cc36fb: mov rax, qword ptr [rbp - 0x18]
    rax = v4204;

    // 0x180cc3703: mov r10, rax
    r10 = v5030;

    // 0x180cc370c: or rdi, rdx
    rdi = v5055;

    // 0x180cc370f: mov rax, r8
    rax = v4982;

    // 0x180cc3744: or rdi, rsi
    rdi = v5150;

    // 0x180cc3755: sub rax, rdi
    rax = v5175;

    // 0x180cc3758: imul rax, qword ptr [rbp - 0xb0]
    rax = v5177;

    // 0x180cc3775: imul rdx, qword ptr [rbp - 0x80]
    rdx = t25;

    // 0x180cc377a: mov r8, rdx
    r8 = v5204;

    // 0x180cc377d: shr r8, 5
    r8 = t26;

    // 0x180cc3781: mov rcx, rdx
    rcx = v5204;

    // 0x180cc3784: shr rcx, 0x12
    rcx = t27;

    // 0x180cc378c: mov eax, edx
    rax = t28;

    // 0x180cc378e: shr eax, 1
    rax = t29;

    // 0x180cc3790: xor eax, r8d
    rax = t30;

    // 0x180cc3793: xor eax, ecx
    rax = t31;

    // 0x180cc3795: mov rdi, rdx
    rdi = v5204;

    // 0x180cc3798: shr rdi, 0x11
    rdi = t32;

    // 0x180cc379c: mov rsi, rdx
    rsi = v5204;

    // 0x180cc379f: shr rsi, 4
    rsi = t33;

    // 0x180cc37a3: mov ecx, edi
    rcx = t34;

    // 0x180cc37a5: mov r10, rdi
    r10 = v5266;

    // 0x180cc37ac: xor ecx, edx
    rcx = t35;

    // 0x180cc37ae: xor cl, sil
    rcx = t36;

    // 0x180cc37b1: mov rdi, rsi
    rdi = v5275;

    // 0x180cc37b8: movzx ecx, cl
    rcx = t37;

    // 0x180cc37bb: shl ecx, 4
    rcx = t38;

    // 0x180cc37be: xor ecx, eax
    rcx = t39;

    // 0x180cc37c0: mov esi, edx
    rsi = t40;

    // 0x180cc37c2: xor esi, edi
    rsi = t41;

    // 0x180cc37c4: xor sil, r10b
    rsi = t42;

    // 0x180cc37c7: movzx esi, sil
    rsi = t43;

    // 0x180cc37ce: shl esi, 4
    rsi = t44;

    // 0x180cc37d1: xor esi, eax
    rsi = t45;

    // 0x180cc37d8: lea r15d, [r9 + rcx]
    r15 = t39;

    // 0x180cc37dc: mov rax, r9
    rax = v4818;

    // 0x180cc37df: mov r9d, r15d
    r9 = t39;

    // 0x180cc37e2: sub r15d, esi
    r15 = t39;

    // 0x180cc37eb: and ecx, r11d
    rcx = t46;

    // 0x180cc37ee: and r9d, r11d
    r9 = t47;

    // 0x180cc37f1: and r15d, r11d
    r15 = t48;

    // 0x180cc37f7: mov r13, rax
    r13 = v5408;

    // 0x180cc3811: mov eax, edx
    rax = t49;

    // 0x180cc3813: shr eax, 0xc
    rax = t50;

    // 0x180cc3816: mov ecx, edx
    rcx = t51;

    // 0x180cc3818: shr ecx, 7
    rcx = t52;

    // 0x180cc381b: xor ecx, eax
    rcx = t53;

    // 0x180cc381d: mov esi, edx
    rsi = t54;

    // 0x180cc381f: shr esi, 0x1d
    rsi = t55;

    // 0x180cc3822: xor esi, ecx
    rsi = t56;

    // 0x180cc3824: mov rax, rdx
    rax = v5204;

    // 0x180cc3827: shr rax, 0xb
    rax = t57;

    // 0x180cc382b: mov ecx, edx
    rcx = t58;

    // 0x180cc382d: shr ecx, 0x18
    rcx = t59;

    // 0x180cc3830: movzx edi, al
    rdi = t60;

    // 0x180cc3833: xor ecx, edi
    rcx = t61;

    // 0x180cc3835: xor ecx, esi
    rcx = t62;

    // 0x180cc3837: mov esi, edx
    rsi = t63;

    // 0x180cc3839: shr esi, 0x10
    rsi = t64;

    // 0x180cc383c: and esi, 7
    rsi = t65;

    // 0x180cc383f: lea edi, [rdx + rdx]
    rdi = t66;

    // 0x180cc3842: xor edi, esi
    rdi = t67;

    // 0x180cc3844: mov r12d, edx
    r12 = t68;

    // 0x180cc3847: shl r12d, 6
    r12 = t69;

    // 0x180cc384b: xor r12d, edi
    r12 = t70;

    // 0x180cc384e: xor r12d, ecx
    r12 = t71;

    // 0x180cc3851: mov r10, rdx
    r10 = v5204;

    // 0x180cc3854: mov ecx, r10d
    rcx = t72;

    // 0x180cc3857: shr ecx, 6
    rcx = t73;

    // 0x180cc385a: xor ecx, eax
    rcx = t74;

    // 0x180cc385c: mov ebx, r10d
    rbx = t75;

    // 0x180cc385f: shr ebx, 0xa
    rbx = t76;

    // 0x180cc3867: mov eax, ebx
    rax = t76;

    // 0x180cc3869: and eax, esi
    rax = t77;

    // 0x180cc386b: xor eax, ecx
    rax = t78;

    // 0x180cc386d: mov ecx, r10d
    rcx = t79;

    // 0x180cc3870: shr ecx, 0x17
    rcx = t80;

    // 0x180cc3873: mov esi, r10d
    rsi = t81;

    // 0x180cc3876: shr esi, 0x1c
    rsi = t82;

    // 0x180cc3879: xor esi, ecx
    rsi = t83;

    // 0x180cc387b: mov edi, r10d
    rdi = t84;

    // 0x180cc387e: shr edi, 0xf
    rdi = t85;

    // 0x180cc3881: and edi, 0xf
    rdi = t86;

    // 0x180cc3884: xor edi, esi
    rdi = t87;

    // 0x180cc3886: xor edi, eax
    rdi = t88;

    // 0x180cc3888: mov esi, r10d
    rsi = t89;

    // 0x180cc388b: shl esi, 7
    rsi = t90;

    // 0x180cc388e: lea eax, [rdx*4]
    rax = t91;

    // 0x180cc3895: xor eax, esi
    rax = t92;

    // 0x180cc3897: xor eax, edi
    rax = t93;

    // 0x180cc38a8: lea edx, [r14 + r12]
    rdx = t71;

    // 0x180cc38ac: and r12d, r11d
    r12 = t94;

    // 0x180cc38af: mov esi, edx
    rsi = t71;

    // 0x180cc38b1: and esi, r11d
    rsi = t95;

    // 0x180cc38c0: sub edx, eax
    rdx = t71;

    // 0x180cc38c2: and r11d, edx
    r11 = t96;

    // 0x180cc38c5: shl edx, 0xb
    rdx = t97;

    // 0x180cc38c8: or edx, r15d
    rdx = t98;

    // 0x180cc38d2: mov r15d, r10d
    r15 = t99;

    // 0x180cc38d5: shr r15d, 9
    r15 = t100;

    // 0x180cc38d9: xor r15d, dword ptr [rbp - 0x40]
    r15 = t101;

    // 0x180cc38dd: mov r9d, r10d
    r9 = t102;

    // 0x180cc38e0: shr r9d, 0x16
    r9 = t103;

    // 0x180cc38e4: xor r9d, dword ptr [rbp - 0x48]
    r9 = t104;

    // 0x180cc38e8: xor r9d, r15d
    r9 = t105;

    // 0x180cc38eb: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5408;

    // 0x180cc38fc: xor ecx, ebx
    rcx = t106;

    // 0x180cc38fe: xor r8d, dword ptr [rbp - 0x20]
    r8 = t107;

    // 0x180cc3902: xor r8d, ecx
    r8 = t108;

    // 0x180cc390a: and r8d, ecx
    r8 = t109;

    // 0x180cc390d: mov ecx, dword ptr [rbp - 0x18]
    rcx = t43;

    // 0x180cc3910: shl ecx, 9
    rcx = t110;

    // 0x180cc3913: or r8d, ecx
    r8 = t111;

    // 0x180cc394f: add r8d, r10d
    r8 = t111;

    // 0x180cc3952: add r8d, ebx
    r8 = t111;

    // 0x180cc3955: sub r8d, esi
    r8 = t111;

    // 0x180cc3958: shl r8d, 0x16
    r8 = t112;

    // 0x180cc395c: and edx, 0x3fffff
    rdx = t113;

    // 0x180cc3962: or edx, r8d
    rdx = t114;

    // 0x180cc3972: mov r9, qword ptr [rbp - 0x78]
    r9 = v3432;

    // 0x180cc3976: mov rsi, r9
    rsi = v6181;

    // 0x180cc3979: xor rsi, rdx
    rsi = t115;

    // 0x180cc397c: imul rsi, rdx
    rsi = t116;

    // 0x180cc3980: mov rcx, rsi
    rcx = v6192;

    // 0x180cc3983: shr rcx, 0x3c
    rcx = t117;

    // 0x180cc3987: mov rax, rsi
    rax = v6192;

    // 0x180cc398a: shr rax, 0x20
    rax = t118;

    // 0x180cc398e: shr rax, cl
    rax = t119;

    // 0x180cc399b: mov r8, r9
    r8 = v6181;

    // 0x180cc399e: mov r10, r9
    r10 = v6181;

    // 0x180cc39a1: xor r8, rdi
    r8 = t120;

    // 0x180cc39a4: imul r8, rdi
    r8 = t121;

    // 0x180cc39a8: mov rcx, r8
    rcx = v6234;

    // 0x180cc39ab: shr rcx, 0x3c
    rcx = t122;

    // 0x180cc39af: mov r9, r8
    r9 = v6234;

    // 0x180cc39b2: shr r9, 0x20
    r9 = t123;

    // 0x180cc39b6: shr r9, cl
    r9 = t124;

    // 0x180cc39b9: xor rax, rsi
    rax = t125;

    // 0x180cc39bc: imul rax, rdx
    rax = t126;

    // 0x180cc39c0: xor r9, r8
    r9 = t127;

    // 0x180cc39c3: imul r9, rdi
    r9 = t128;

    // 0x180cc39c7: xor r9, rax
    r9 = t129;

    // 0x180cc39d4: add rdx, r9
    rdx = t130;

    // 0x180cc39e1: mov rdi, r10
    rdi = v6225;

    // 0x180cc39e4: xor rdi, rsi
    rdi = t131;

    // 0x180cc39e7: imul rdi, rsi
    rdi = t132;

    // 0x180cc39eb: mov rcx, rdi
    rcx = v6313;

    // 0x180cc39ee: shr rcx, 0x3c
    rcx = t133;

    // 0x180cc39f2: mov r8, rdi
    r8 = v6313;

    // 0x180cc39f5: shr r8, 0x20
    r8 = t134;

    // 0x180cc39f9: shr r8, cl
    r8 = t135;

    // 0x180cc39fc: xor r8, rdi
    r8 = t136;

    // 0x180cc39ff: imul r8, rsi
    r8 = t137;

    // 0x180cc3a03: xor r8, rax
    r8 = t138;

    // 0x180cc3a10: xor rdi, r8
    rdi = t139;

    // 0x180cc3a1d: mov r8, r10
    r8 = v6225;

    // 0x180cc3a20: xor r8, rsi
    r8 = t140;

    // 0x180cc3a23: imul r8, rsi
    r8 = t141;

    // 0x180cc3a27: mov rcx, r8
    rcx = v6380;

    // 0x180cc3a2a: shr rcx, 0x3c
    rcx = t142;

    // 0x180cc3a2e: mov r9, r8
    r9 = v6380;

    // 0x180cc3a31: shr r9, 0x20
    r9 = t143;

    // 0x180cc3a35: shr r9, cl
    r9 = t144;

    // 0x180cc3a38: xor r9, r8
    r9 = t145;

    // 0x180cc3a3b: imul r9, rsi
    r9 = t146;

    // 0x180cc3a3f: xor r9, rax
    r9 = t147;

    // 0x180cc3a4c: xor rcx, r9
    rcx = t148;

    // 0x180cc3a51: or rcx, rdi
    rcx = t149;

    // 0x180cc3a54: sete sil
    rsi = t150;

    // 0x180cc3a62: mov r8, r10
    r8 = v6225;

    // 0x180cc3a65: xor r8, rdi
    r8 = t151;

    // 0x180cc3a68: imul r8, rdi
    r8 = t152;

    // 0x180cc3a6c: mov rcx, r8
    rcx = v6463;

    // 0x180cc3a6f: shr rcx, 0x3c
    rcx = t153;

    // 0x180cc3a73: mov r9, r8
    r9 = v6463;

    // 0x180cc3a76: shr r9, 0x20
    r9 = t154;

    // 0x180cc3a7a: shr r9, cl
    r9 = t155;

    // 0x180cc3a7d: xor r9, r8
    r9 = t156;

    // 0x180cc3a80: imul r9, rdi
    r9 = t157;

    // 0x180cc3a84: xor r9, rax
    r9 = t158;

    // 0x180cc3a97: sete r11b
    r11 = t159;

    // 0x180cc3a9b: and r11d, esi
    r11 = t160;

    // 0x180cc3a9e: imul r11, rdx
    r11 = t161;

    // 0x180cc3abb: mov r8, rax
    r8 = v6543;

    // 0x180cc3abe: mov rdx, rax
    rdx = v6543;

    // 0x180cc3ac1: xor r8, rsi
    r8 = v6547;

    // 0x180cc3ac8: mov rcx, r8
    rcx = v6560;

    // 0x180cc3acf: mov rax, r8
    rax = v6560;

    // 0x180cc3ad6: shr rax, cl
    rax = v6575;

    // 0x180cc3ae3: mov r10, rdx
    r10 = v6551;

    // 0x180cc3ae6: xor r10, r9
    r10 = v6589;

    // 0x180cc3aed: mov rcx, r10
    rcx = v6600;

    // 0x180cc3af4: mov rdi, r10
    rdi = v6600;

    // 0x180cc3b1c: mov r9, rcx
    r9 = v6660;

    // 0x180cc3b30: mov rsi, rdx
    rsi = v6551;

    // 0x180cc3b33: xor rsi, rax
    rsi = v6680;

    // 0x180cc3b3a: mov rcx, rsi
    rcx = v6691;

    // 0x180cc3b41: mov r8, rsi
    r8 = v6691;

    // 0x180cc3b62: mov rsi, rax
    rsi = v6740;

    // 0x180cc3b6c: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2794;

    // 0x180cc3b76: mov r13, qword ptr [rbp - 0x10]
    r13 = v2853;

    // 0x180cc3b8b: sub r14, r11
    r14 = t162;

    // 0x180cc3b93: add r14, rcx
    r14 = t163;

    // 0x180cc3b96: imul r14, rax
    r14 = v6796;

    // 0x180cc3b9e: mov rax, r9
    rax = v6667;

    // 0x180cc3bb1: mov rsi, rdx
    rsi = v6551;

    // 0x180cc3bb4: mov r9, rdx
    r9 = v6551;

    // 0x180cc3bbe: xor rsi, rax
    rsi = v6830;

    // 0x180cc3bc5: mov rcx, rsi
    rcx = v6854;

    // 0x180cc3bcc: mov r8, rsi
    r8 = v6854;

    // 0x180cc3bfc: mov r10, rcx
    r10 = v6935;

    // 0x180cc3c09: xor r9, r8
    r9 = v6939;

    // 0x180cc3c10: mov rcx, r9
    rcx = v6948;

    // 0x180cc3c17: mov rsi, r9
    rsi = v6948;

    // 0x180cc3c27: mov rdx, r10
    rdx = v6979;

    // 0x180cc3c38: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3419;

    // 0x180cc3c3f: add rcx, r11
    rcx = t164;

    // 0x180cc3c46: add r11, r14
    r11 = t165;

    // 0x180cc3c49: sub rsi, r11
    rsi = t166;

    // 0x180cc3c56: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4119;

    // 0x180cc3c5d: mov r10, rbx
    r10 = v7056;

    // 0x180cc3c60: xor r10, r9
    r10 = v7054;

    // 0x180cc3c67: mov rcx, r10
    rcx = v7067;

    // 0x180cc3c6e: mov r8, r10
    r8 = v7067;

    // 0x180cc3c82: add rdi, rsi
    rdi = t167;

    // 0x180cc3c96: mov r9, rbx
    r9 = v7056;

    // 0x180cc3c99: xor r9, rsi
    r9 = v7117;

    // 0x180cc3ca0: mov rcx, r9
    rcx = v7128;

    // 0x180cc3ca7: mov r10, r9
    r10 = v7128;

    // 0x180cc3cd2: mov r10, rbx
    r10 = v7056;

    // 0x180cc3cd5: mov rax, rbx
    rax = v7056;

    // 0x180cc3cd8: xor r10, r9
    r10 = v7184;

    // 0x180cc3cdf: mov rcx, r10
    rcx = v7197;

    // 0x180cc3ce6: mov rbx, r10
    rbx = v7197;

    // 0x180cc3d1b: mov r9, rax
    r9 = v7188;

    // 0x180cc3d1e: mov rdx, rax
    rdx = v7188;

    // 0x180cc3d21: xor r9, rsi
    r9 = v7266;

    // 0x180cc3d28: mov rcx, r9
    rcx = v7279;

    // 0x180cc3d2f: mov r10, r9
    r10 = v7279;

    // 0x180cc3d60: mov r10, rax
    r10 = v7349;

    // 0x180cc3d71: mov r9, rdx
    r9 = v7270;

    // 0x180cc3d74: xor r9, rsi
    r9 = v7369;

    // 0x180cc3d7b: mov rcx, r9
    rcx = v7380;

    // 0x180cc3d82: mov rax, r9
    rax = v7380;

    // 0x180cc3d89: shr rax, cl
    rax = v7395;

    // 0x180cc3d9d: add r11, rdi
    r11 = v7038;

    // 0x180cc3da0: mov rcx, rax
    rcx = v7420;

    // 0x180cc3da3: sub rcx, r11
    rcx = t168;

    // 0x180cc3db0: add r8, rcx
    r8 = t169;

    // 0x180cc3dc1: sub r9, r11
    r9 = t170;

    // 0x180cc3dc4: sub r9, r8
    r9 = v7472;

    // 0x180cc3dd1: mov r10, qword ptr [rbp - 0x28]
    r10 = v3095;

    // 0x180cc3dd5: xor r10, rsi
    r10 = v7488;

    // 0x180cc3ddc: mov rcx, r10
    rcx = v7499;

    // 0x180cc3de3: mov rdx, r10
    rdx = v7499;

    // 0x180cc3dff: mov rax, qword ptr [rbp - 0x60]
    rax = v3085;

    // 0x180cc3e0f: imul r9, rcx
    r9 = v7480;

    // 0x180cc3e13: mov rcx, rdx
    rcx = v7539;

    // 0x180cc3e16: sub rcx, r11
    rcx = t171;

    // 0x180cc3e19: sub rcx, r8
    rcx = v7587;

    // 0x180cc3e1c: sub rcx, r9
    rcx = t172;

    // 0x180cc3e29: add r10, rcx
    r10 = t173;

    // 0x180cc3e36: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4958;

    // 0x180cc3e3a: mov r15, rdx
    r15 = v7623;

    // 0x180cc3e3d: xor r15, rsi
    r15 = v7621;

    // 0x180cc3e44: mov rcx, r15
    rcx = v7634;

    // 0x180cc3e4b: mov r14, r15
    r14 = v7634;

    // 0x180cc3e5f: mov r13, rdx
    r13 = v7623;

    // 0x180cc3e62: xor r13, r12
    r13 = v7663;

    // 0x180cc3e69: mov rcx, r13
    rcx = v7674;

    // 0x180cc3e70: mov rbx, r13
    rbx = v7674;

    // 0x180cc3e88: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4862;

    // 0x180cc3e92: imul r10, rcx
    r10 = v7613;

    // 0x180cc3eb8: mov r15, rdx
    r15 = v7623;

    // 0x180cc3ebb: xor r15, r14
    r15 = v7782;

    // 0x180cc3ec2: mov rcx, r15
    rcx = v7793;

    // 0x180cc3ec9: mov r12, r15
    r12 = v7793;

    // 0x180cc3efb: mov r12, rdx
    r12 = v7623;

    // 0x180cc3efe: xor r12, r15
    r12 = v7859;

    // 0x180cc3f05: mov rcx, r12
    rcx = v7870;

    // 0x180cc3f0c: mov r13, r12
    r13 = v7870;

    // 0x180cc3f3a: mov r15, rax
    r15 = v7938;

    // 0x180cc3f47: mov r14, rdx
    r14 = v7623;

    // 0x180cc3f4a: xor r14, rsi
    r14 = v7947;

    // 0x180cc3f51: mov rcx, r14
    rcx = v7958;

    // 0x180cc3f58: mov rax, r14
    rax = v7958;

    // 0x180cc3f73: mov rcx, rax
    rcx = v7998;

    // 0x180cc3f76: sub rcx, r11
    rcx = t174;

    // 0x180cc3f79: sub rcx, r8
    rcx = v8018;

    // 0x180cc3f7c: sub rcx, r9
    rcx = t175;

    // 0x180cc3f7f: sub rcx, r10
    rcx = t176;

    // 0x180cc3f8c: add rsi, rcx
    rsi = t177;

    // 0x180cc3f8f: mov rax, qword ptr [rbp - 0x20]
    rax = v6804;

    // 0x180cc3f93: add rax, qword ptr [rbp - 0x48]
    rax = t178;

    // 0x180cc3f97: add rax, rdi
    rax = v8062;

    // 0x180cc3f9a: add rax, r8
    rax = v8070;

    // 0x180cc3f9d: add rax, r9
    rax = t179;

    // 0x180cc3fa0: add rax, r10
    rax = t180;

    // 0x180cc3fb1: add rax, rcx
    rax = t181;

    // 0x180cc3fb4: add rax, rsi
    rax = v8108;

    // 0x180cc3fbb: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2942;

    // 0x180cc3fbf: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3769;

    // 0x180cc3fc6: sub rcx, rsi
    rcx = v8135;

    // 0x180cc3fc9: mov r11, qword ptr [rbp - 0x18]
    r11 = v6766;

    // 0x180cc3fcd: mov rax, r11
    rax = v8147;

    // 0x180cc3fd0: mov r9, qword ptr [rbp - 0x68]
    r9 = v7568;

    // 0x180cc3fd7: mov r14, qword ptr [rbp - 0x40]
    r14 = v6979;

    // 0x180cc3fdb: or rax, r14
    rax = v8153;

    // 0x180cc3fde: mov r8, qword ptr [rbp - 0x10]
    r8 = v7349;

    // 0x180cc3fe2: or rax, r8
    rax = v8162;

    // 0x180cc3fec: mov r10, qword ptr [rbp - 0x30]
    r10 = v7727;

    // 0x180cc3ff3: or rax, r15
    rax = v8191;

    // 0x180cc4001: imul rcx, rax
    rcx = v8139;

    // 0x180cc4005: add rcx, rsi
    rcx = v8227;

    // 0x180cc400c: mov rax, qword ptr [rbp - 0xe8]
    rax = v6917;

    // 0x180cc401a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3432;

    // 0x180cc401e: sub rdi, rdx
    rdi = v8259;

    // 0x180cc4034: or rax, r8
    rax = v8285;

    // 0x180cc403e: imul rax, rdi
    rax = v8261;

    // 0x180cc404c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2794;

    // 0x180cc4056: sub rcx, rdx
    rcx = v8313;

    // 0x180cc4059: sub rcx, rax
    rcx = t182;

    // 0x180cc4066: add rbx, rcx
    rbx = t183;

    // 0x180cc4069: sub rdi, rax
    rdi = t184;

    // 0x180cc406c: add rax, rdx
    rax = v8305;

    // 0x180cc406f: mov rcx, rbx
    rcx = v8338;

    // 0x180cc4072: imul rcx, r9
    rcx = v8362;

    // 0x180cc4076: add rax, rcx
    rax = t185;

    // 0x180cc4079: sub rdi, rcx
    rdi = t186;

    // 0x180cc407c: sub rbx, rcx
    rbx = t187;

    // 0x180cc407f: imul rdi, r10
    rdi = v8376;

    // 0x180cc408c: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5638;

    // 0x180cc4093: mov esi, edx
    rsi = t188;

    // 0x180cc4095: shl esi, cl
    rsi = t189;

    // 0x180cc4097: add rax, rdi
    rax = t190;

    // 0x180cc409a: sub rbx, rdi
    rbx = t191;

    // 0x180cc409d: xor esi, edx
    rsi = t192;

    // 0x180cc40a8: mov edi, esi
    rdi = t192;

    // 0x180cc40aa: shr edi, cl
    rdi = t193;

    // 0x180cc40ac: xor edi, esi
    rdi = t194;

    // 0x180cc40b7: mov esi, edi
    rsi = t194;

    // 0x180cc40b9: shl esi, cl
    rsi = t195;

    // 0x180cc40bb: xor esi, edi
    rsi = t196;

    // 0x180cc40c1: ror esi, 1
    rsi = t197;

    // 0x180cc40c3: add rbx, rax
    rbx = v8426;

    // 0x180cc40d4: imul r9, rsi
    r9 = t198;

    // 0x180cc40e2: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6551;

    // 0x180cc40e9: mov rsi, rdx
    rsi = v8556;

    // 0x180cc40ec: xor rsi, rax
    rsi = v8554;

    // 0x180cc40f3: mov rcx, rsi
    rcx = v8567;

    // 0x180cc40fa: mov r8, rsi
    r8 = v8567;

    // 0x180cc4115: xor rdx, rax
    rdx = v8607;

    // 0x180cc411c: mov rcx, rdx
    rcx = v8616;

    // 0x180cc4123: mov r12, rdx
    r12 = v8616;

    // 0x180cc4151: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3458;

    // 0x180cc4155: sub r9, rcx
    r9 = t199;

    // 0x180cc4158: imul r9, r11
    r9 = v8684;

    // 0x180cc415c: lea rdx, [rcx + r9]
    rdx = t200;

    // 0x180cc4167: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x180cc416b: sub rax, rdx
    rax = t201;

    // 0x180cc416e: add r10, rax
    r10 = t202;

    // 0x180cc417f: imul r13, rcx
    r13 = t203;

    // 0x180cc4183: add r9, r10
    r9 = v8692;

    // 0x180cc4186: sub r13, r9
    r13 = t204;

    // 0x180cc4189: neg r9
    r9 = t205;

    // 0x180cc418c: mov r8, r9
    r8 = v8753;

    // 0x180cc418f: sub r8, rcx
    r8 = t206;

    // 0x180cc419c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3095;

    // 0x180cc41a0: mov rsi, rbx
    rsi = v8773;

    // 0x180cc41a3: xor rsi, rax
    rsi = v8771;

    // 0x180cc41aa: mov rcx, rsi
    rcx = v8784;

    // 0x180cc41b1: mov rdx, rsi
    rdx = v8784;

    // 0x180cc41c5: mov r14, rbx
    r14 = v8773;

    // 0x180cc41c8: xor r14, rdi
    r14 = v8813;

    // 0x180cc41cf: mov rcx, r14
    rcx = v8824;

    // 0x180cc41d6: mov r15, r14
    r15 = v8824;

    // 0x180cc420b: mov rcx, r13
    rcx = v8745;

    // 0x180cc4217: sub r8, rcx
    r8 = v8763;

    // 0x180cc421a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4958;

    // 0x180cc421e: lea r11, [r8 + rcx]
    r11 = v8917;

    // 0x180cc4222: imul r11, qword ptr [rbp - 0x68]
    r11 = v8927;

    // 0x180cc424a: mov rax, qword ptr [rbp - 0x158]
    rax = v3099;

    // 0x180cc425e: add rcx, rax
    rcx = v8977;

    // 0x180cc4261: mov rax, rdx
    rax = v8952;

    // 0x180cc4278: mov r15, rcx
    r15 = v8992;

    // 0x180cc4283: add rcx, rax
    rcx = v9011;

    // 0x180cc4289: mov r15, rcx
    r15 = v9032;

    // 0x180cc428f: add r15, r15
    r15 = v9050;

    // 0x180cc4292: lea rax, [rcx + rdi]
    rax = v8935;

    // 0x180cc4296: mov r13, rax
    r13 = v9065;

    // 0x180cc4299: sub rax, r15
    rax = v9065;

    // 0x180cc429f: mov r15, rcx
    r15 = v9032;

    // 0x180cc42a9: mov rsi, rdi
    rsi = v8935;

    // 0x180cc42b0: mov rdx, rcx
    rdx = v9032;

    // 0x180cc42d2: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5157;

    // 0x180cc42d9: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5185;

    // 0x180cc42e0: mov esi, dword ptr [rbp - 0x34]
    rsi = t114;

    // 0x180cc42fb: sub r8, r11
    r8 = t207;

    // 0x180cc42fe: add r8, rax
    r8 = t208;

    // 0x180cc4301: add r10, qword ptr [rbp - 0xb8]
    r10 = v8696;

    // 0x180cc4308: mov rax, qword ptr [rbp - 0x80]
    rax = v8902;

    // 0x180cc430c: sub r9, rax
    r9 = v8753;

    // 0x180cc430f: add r10, rax
    r10 = v9234;

    // 0x180cc4312: sub r9, r11
    r9 = t209;

    // 0x180cc4315: add r10, r11
    r10 = t210;

    // 0x180cc4318: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7727;

    // 0x180cc431c: imul r8, rbx
    r8 = v9226;

    // 0x180cc4320: sub r9, r8
    r9 = t211;

    // 0x180cc4323: add r10, r8
    r10 = t212;

    // 0x180cc4326: mov r11, qword ptr [rbp - 0x60]
    r11 = v7945;

    // 0x180cc432e: add r10, r9
    r10 = v9290;

    // 0x180cc4369: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3510;

    // 0x180cc4370: xor rcx, rdi
    rcx = t213;

    // 0x180cc4373: mov r8, qword ptr [rbp - 0x178]
    r8 = v3471;

    // 0x180cc437a: sub r8, rcx
    r8 = t214;

    // 0x180cc437d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8287;

    // 0x180cc4384: imul rdx, r8
    rdx = v9361;

    // 0x180cc4388: add rcx, rdx
    rcx = t215;

    // 0x180cc438b: mov r9, rdx
    r9 = v9371;

    // 0x180cc438e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2792;

    // 0x180cc4392: sub rdx, rcx
    rdx = t216;

    // 0x180cc4395: add rax, rdx
    rax = t217;

    // 0x180cc43a6: mov r13, qword ptr [rbp - 0x68]
    r13 = v7568;

    // 0x180cc43aa: imul rax, r13
    rax = v9395;

    // 0x180cc43ae: sub rdx, rcx
    rdx = t218;

    // 0x180cc43b1: sub rdx, rax
    rdx = t219;

    // 0x180cc43be: add rsi, rdx
    rsi = t220;

    // 0x180cc43c1: add r9, rax
    r9 = t221;

    // 0x180cc43c4: sub r8, r9
    r8 = t222;

    // 0x180cc43c7: add rax, rcx
    rax = t223;

    // 0x180cc43ca: imul rsi, rbx
    rsi = v9433;

    // 0x180cc43ce: sub r8, rsi
    r8 = t224;

    // 0x180cc43d1: add rax, rsi
    rax = t225;

    // 0x180cc43d8: mov rbx, r11
    rbx = v9298;

    // 0x180cc43db: add rax, r8
    rax = v9477;

    // 0x180cc43de: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3484;

    // 0x180cc43e5: mov rcx, rsi
    rcx = v9499;

    // 0x180cc43e8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4119;

    // 0x180cc43ef: sub rcx, rdx
    rcx = v9501;

    // 0x180cc43f2: mov r15, qword ptr [rbp - 0xf8]
    r15 = v8198;

    // 0x180cc43f9: imul rcx, r15
    rcx = v9505;

    // 0x180cc43fd: add rcx, rdx
    rcx = v9515;

    // 0x180cc4400: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3996;

    // 0x180cc4407: imul rdx, r15
    rdx = v9527;

    // 0x180cc4412: mov r11, qword ptr [rbp - 0x138]
    r11 = v4840;

    // 0x180cc4419: or r11, qword ptr [rbp - 0x140]
    r11 = v4736;

    // 0x180cc4420: mov r8, qword ptr [rbp - 0x190]
    r8 = v3497;

    // 0x180cc4427: sub rsi, r8
    rsi = t226;

    // 0x180cc442a: mov r9, rsi
    r9 = v9552;

    // 0x180cc442d: or r11, qword ptr [rbp - 0x148]
    r11 = v4687;

    // 0x180cc4434: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2673;

    // 0x180cc443b: mov r11, qword ptr [rbp - 0x20]
    r11 = v8116;

    // 0x180cc4442: mov r11, qword ptr [rbp - 0x58]
    r11 = v8231;

    // 0x180cc444a: mov r11, qword ptr [rbp - 0x78]
    r11 = v8529;

    // 0x180cc446b: setne al
    rax = t227;

    // 0x180cc446e: or al, byte ptr [rbp - 1]
    rax = t227;

    // 0x180cc447d: add rax, r8
    rax = v9550;

    // 0x180cc4487: mov rax, rdi
    rax = v9350;

    // 0x180cc448a: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3641;

    // 0x180cc4491: sub rax, rcx
    rax = v9702;

    // 0x180cc4494: imul rax, r15
    rax = v9706;

    // 0x180cc4498: add rax, rcx
    rax = v9714;

    // 0x180cc44a2: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3523;

    // 0x180cc44a9: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3897;

    // 0x180cc44b0: sub rax, rcx
    rax = v9737;

    // 0x180cc44b3: imul rax, r15
    rax = v9741;

    // 0x180cc44b7: add rax, rcx
    rax = v9749;

    // 0x180cc44c1: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3536;

    // 0x180cc44c8: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3833;

    // 0x180cc44cf: sub rax, rcx
    rax = v9772;

    // 0x180cc44d2: imul rax, r15
    rax = v9776;

    // 0x180cc44d6: add rax, rcx
    rax = v9784;

    // 0x180cc44e0: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3549;

    // 0x180cc44e7: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3972;

    // 0x180cc44ee: sub rax, rcx
    rax = v9807;

    // 0x180cc44f1: imul rax, r15
    rax = v9811;

    // 0x180cc44f5: add rax, rcx
    rax = v9819;

    // 0x180cc4509: mov rax, qword ptr [rbp - 0x28]
    rax = v3095;

    // 0x180cc4548: add rdx, r9
    rdx = v9882;

    // 0x180cc454b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6766;

    // 0x180cc454f: imul rdx, rcx
    rdx = v9884;

    // 0x180cc456a: mov r11, rdx
    r11 = v9927;

    // 0x180cc457e: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3419;

    // 0x180cc4585: sub rbx, qword ptr [rbp - 0x50]
    rbx = v9947;

    // 0x180cc4596: imul rax, rcx
    rax = v9959;

    // 0x180cc45a4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7349;

    // 0x180cc45ac: mov rax, qword ptr [rbp - 0x128]
    rax = v7539;

    // 0x180cc45b6: sub rax, r8
    rax = v10006;

    // 0x180cc45d8: imul rdx, rcx
    rdx = v10036;

    // 0x180cc45ed: imul rcx, rax
    rcx = v10059;

    // 0x180cc45f1: mov rax, qword ptr [rbp - 0x40]
    rax = v6979;

    // 0x180cc45f5: mov rdx, r11
    rdx = v9935;

    // 0x180cc4614: sub r10, rdx
    r10 = v9909;

    // 0x180cc461b: sub rcx, r11
    rcx = v10061;

    // 0x180cc462f: mov rdi, rdx
    rdi = v10128;

    // 0x180cc4640: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3562;

    // 0x180cc4647: imul rdx, rax
    rdx = t228;

    // 0x180cc464b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3705;

    // 0x180cc4652: sub rax, rsi
    rax = v10147;

    // 0x180cc4655: mov r14, qword ptr [rbp - 0x110]
    r14 = v8171;

    // 0x180cc465c: imul r14, rax
    r14 = v10155;

    // 0x180cc4660: sub rdx, rsi
    rdx = v10149;

    // 0x180cc4663: sub rdx, r14
    rdx = t229;

    // 0x180cc4666: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7727;

    // 0x180cc466a: imul rdx, rsi
    rdx = v10177;

    // 0x180cc466e: imul r15, rsi
    r15 = v10024;

    // 0x180cc4672: sub rcx, rdi
    rcx = v10110;

    // 0x180cc4682: imul r12, r13
    r12 = v10205;

    // 0x180cc469a: imul rdi, rsi
    rdi = v10238;

    // 0x180cc469e: mov rcx, rsi
    rcx = v10185;

    // 0x180cc46a4: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9846;

    // 0x180cc46a8: mov r13, qword ptr [rbp - 0x28]
    r13 = v9894;

    // 0x180cc46ac: add rsi, r13
    rsi = v10261;

    // 0x180cc46b2: mov r13, qword ptr [rbp - 0x90]
    r13 = v10069;

    // 0x180cc46b9: add rsi, r13
    rsi = v10263;

    // 0x180cc46bc: sub r9, r13
    r9 = v10271;

    // 0x180cc46bf: add rsi, r10
    rsi = v10281;

    // 0x180cc46c2: mov r13, rsi
    r13 = v10297;

    // 0x180cc46c5: sub r9, r10
    r9 = v10289;

    // 0x180cc46c8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7945;

    // 0x180cc46cc: or rcx, rsi
    rcx = v10252;

    // 0x180cc46cf: imul r9, rcx
    r9 = v10307;

    // 0x180cc46d6: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2673;

    // 0x180cc46e4: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3705;

    // 0x180cc46eb: add rcx, r14
    rcx = v10165;

    // 0x180cc46ee: sub rax, r14
    rax = t230;

    // 0x180cc46f1: add rcx, rdx
    rcx = t231;

    // 0x180cc46f4: sub rax, rdx
    rax = t232;

    // 0x180cc46fb: add rax, rcx
    rax = v10367;

    // 0x180cc4705: mov rax, qword ptr [rbp - 0x50]
    rax = v4958;

    // 0x180cc4709: add rax, qword ptr [rbp - 0x70]
    rax = v9967;

    // 0x180cc4714: add rax, r8
    rax = v10408;

    // 0x180cc4717: sub rbx, r8
    rbx = v10416;

    // 0x180cc471d: mov rcx, rax
    rcx = v10440;

    // 0x180cc4734: add rax, rcx
    rax = v10448;

    // 0x180cc476d: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3445;

    // 0x180cc4777: add rax, qword ptr [rbp - 0x48]
    rax = t233;

    // 0x180cc4782: mov rax, qword ptr [rbp - 0x18]
    rax = v10217;

    // 0x180cc479a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10044;

    // 0x180cc47a4: add rdx, r11
    rdx = v10578;

    // 0x180cc47a7: add rdx, qword ptr [rbp - 0x10]
    rdx = v10586;

    // 0x180cc47b1: add rdx, rax
    rdx = v10610;

    // 0x180cc47b4: add rdx, qword ptr [rbp - 0x20]
    rdx = t234;

    // 0x180cc47c2: add rax, rdx
    rax = t235;

    // 0x180cc47c5: mov r12, r10
    r12 = v10336;

    // 0x180cc47cf: pop rbp
    rbp = v2057;

    // 0x180efd9e1: mov rbp, rsp
    rbp = v10659;

    // 0x180efd9eb: mov rax, qword ptr [r12 + 0xc0]
    rax = v9533;

    // 0x180efd9f3: mov r8, qword ptr [r12 + 0x198]
    r8 = v10472;

    // 0x180efda33: mov rdi, qword ptr [r12 + 0x178]
    rdi = v10387;

    // 0x180efda53: mov rcx, r9
    rcx = v10775;

    // 0x180efda6d: add r13, rsi
    r13 = v10807;

    // 0x180efda9e: mov rdx, rcx
    rdx = v10871;

    // 0x180efdab5: imul rcx, rdi
    rcx = t236;

    // 0x180efdabe: mov rax, rcx
    rax = v10901;

    // 0x180efdac1: mov r14, rcx
    r14 = v10901;

    // 0x180efdac4: and rax, rdi
    rax = t237;

    // 0x180efdad1: mov r10, rax
    r10 = v10911;

    // 0x180efdad4: mov rsi, rax
    rsi = v10911;

    // 0x180efdad7: xor r10, r8
    r10 = t238;

    // 0x180efdada: imul r10, r8
    r10 = t239;

    // 0x180efdade: mov rcx, r10
    rcx = v10931;

    // 0x180efdae1: shr rcx, 0x3c
    rcx = t240;

    // 0x180efdae5: mov rax, r10
    rax = v10931;

    // 0x180efdae8: shr rax, 0x20
    rax = t241;

    // 0x180efdaec: shr rax, cl
    rax = t242;

    // 0x180efdaef: xor rax, r10
    rax = t243;

    // 0x180efdaf2: imul rax, r8
    rax = t244;

    // 0x180efdb00: mov r10, rsi
    r10 = v10922;

    // 0x180efdb03: xor r10, r8
    r10 = t245;

    // 0x180efdb06: imul r10, r8
    r10 = t246;

    // 0x180efdb0a: mov rcx, r10
    rcx = v10982;

    // 0x180efdb0d: shr rcx, 0x3c
    rcx = t247;

    // 0x180efdb11: mov r11, r10
    r11 = v10982;

    // 0x180efdb14: shr r11, 0x20
    r11 = t248;

    // 0x180efdb18: shr r11, cl
    r11 = t249;

    // 0x180efdb1b: xor r11, r10
    r11 = t250;

    // 0x180efdb1e: imul r11, r8
    r11 = t251;

    // 0x180efdb22: xor r11, rax
    r11 = t252;

    // 0x180efdb2f: xor r8, r11
    r8 = t253;

    // 0x180efdb40: mov r11, rsi
    r11 = v10922;

    // 0x180efdb43: xor r11, r10
    r11 = t254;

    // 0x180efdb46: imul r11, r10
    r11 = t255;

    // 0x180efdb4a: mov rcx, r11
    rcx = v11060;

    // 0x180efdb4d: shr rcx, 0x3c
    rcx = t256;

    // 0x180efdb51: mov rbx, r11
    rbx = v11060;

    // 0x180efdb54: shr rbx, 0x20
    rbx = t257;

    // 0x180efdb58: shr rbx, cl
    rbx = t258;

    // 0x180efdb5b: xor rbx, r11
    rbx = t259;

    // 0x180efdb5e: imul rbx, r10
    rbx = t260;

    // 0x180efdb62: xor rbx, rax
    rbx = t261;

    // 0x180efdb73: xor rcx, rbx
    rcx = t262;

    // 0x180efdb78: or rcx, r8
    rcx = t263;

    // 0x180efdb82: sete bl
    rbx = t264;

    // 0x180efdb8f: mov r10, rsi
    r10 = v10922;

    // 0x180efdb92: xor r10, r8
    r10 = t265;

    // 0x180efdb95: imul r10, r8
    r10 = t266;

    // 0x180efdb99: mov rcx, r10
    rcx = v11165;

    // 0x180efdb9c: shr rcx, 0x3c
    rcx = t267;

    // 0x180efdba0: mov r11, r10
    r11 = v11165;

    // 0x180efdba3: shr r11, 0x20
    r11 = t268;

    // 0x180efdba7: shr r11, cl
    r11 = t269;

    // 0x180efdbaa: xor r11, r10
    r11 = t270;

    // 0x180efdbad: imul r11, r8
    r11 = t271;

    // 0x180efdbb1: xor r11, rax
    r11 = t272;

    // 0x180efdbbe: xor rcx, r11
    rcx = t273;

    // 0x180efdbcd: sete cl
    rcx = t274;

    // 0x180efdbd0: and ecx, ebx
    rcx = t275;

    // 0x180efdbd2: mov rsi, rcx
    rsi = v11237;

    // 0x180efdbe3: mov rax, r14
    rax = v10909;

    // 0x180efdbe6: mov rbx, r14
    rbx = v10909;

    // 0x180efdbe9: xor rbx, r11
    rbx = t276;

    // 0x180efdbec: imul rbx, r11
    rbx = t277;

    // 0x180efdbf0: mov rcx, rbx
    rcx = v11270;

    // 0x180efdbf3: shr rcx, 0x3c
    rcx = t278;

    // 0x180efdbf7: mov r10, rbx
    r10 = v11270;

    // 0x180efdbfa: shr r10, 0x20
    r10 = t279;

    // 0x180efdbfe: shr r10, cl
    r10 = t280;

    // 0x180efdc0b: mov r15, rax
    r15 = v11259;

    // 0x180efdc0e: xor r15, r14
    r15 = t281;

    // 0x180efdc11: imul r15, r14
    r15 = t282;

    // 0x180efdc15: mov rcx, r15
    rcx = v11310;

    // 0x180efdc18: shr rcx, 0x3c
    rcx = t283;

    // 0x180efdc1c: mov r8, r15
    r8 = v11310;

    // 0x180efdc1f: shr r8, 0x20
    r8 = t284;

    // 0x180efdc23: shr r8, cl
    r8 = t285;

    // 0x180efdc26: xor r10, rbx
    r10 = t286;

    // 0x180efdc29: imul r10, r11
    r10 = t287;

    // 0x180efdc2d: xor r8, r15
    r8 = t288;

    // 0x180efdc30: imul r8, r14
    r8 = t289;

    // 0x180efdc34: xor r10, r8
    r10 = t290;

    // 0x180efdc41: add rcx, r10
    rcx = t291;

    // 0x180efdc52: mov r11, rax
    r11 = v11259;

    // 0x180efdc55: xor r11, r10
    r11 = t292;

    // 0x180efdc58: imul r11, r10
    r11 = t293;

    // 0x180efdc5c: mov rcx, r11
    rcx = v11400;

    // 0x180efdc5f: shr rcx, 0x3c
    rcx = t294;

    // 0x180efdc63: mov rbx, r11
    rbx = v11400;

    // 0x180efdc66: shr rbx, 0x20
    rbx = t295;

    // 0x180efdc6a: shr rbx, cl
    rbx = t296;

    // 0x180efdc6d: xor rbx, r11
    rbx = t297;

    // 0x180efdc70: imul rbx, r10
    rbx = t298;

    // 0x180efdc74: xor rbx, r8
    rbx = t299;

    // 0x180efdc81: xor r10, rbx
    r10 = t300;

    // 0x180efdc8e: mov rbx, rax
    rbx = v11259;

    // 0x180efdc91: mov r15, rax
    r15 = v11259;

    // 0x180efdc9b: xor rbx, r11
    rbx = t301;

    // 0x180efdc9e: imul rbx, r11
    rbx = t302;

    // 0x180efdca2: mov rcx, rbx
    rcx = v11480;

    // 0x180efdca5: shr rcx, 0x3c
    rcx = t303;

    // 0x180efdca9: mov r14, rbx
    r14 = v11480;

    // 0x180efdcac: shr r14, 0x20
    r14 = t304;

    // 0x180efdcb0: shr r14, cl
    r14 = t305;

    // 0x180efdcb3: xor r14, rbx
    r14 = t306;

    // 0x180efdcb6: imul r14, r11
    r14 = t307;

    // 0x180efdcba: xor r14, r8
    r14 = t308;

    // 0x180efdcc7: xor rcx, r14
    rcx = t309;

    // 0x180efdccc: or rcx, r10
    rcx = t310;

    // 0x180efdccf: sete al
    rax = t311;

    // 0x180efdcdf: mov r11, r15
    r11 = v11460;

    // 0x180efdce2: xor r11, r10
    r11 = t312;

    // 0x180efdce5: imul r11, r10
    r11 = t313;

    // 0x180efdce9: mov rcx, r11
    rcx = v11570;

    // 0x180efdcec: shr rcx, 0x3c
    rcx = t314;

    // 0x180efdcf0: mov rbx, r11
    rbx = v11570;

    // 0x180efdcf3: shr rbx, 0x20
    rbx = t315;

    // 0x180efdcf7: shr rbx, cl
    rbx = t316;

    // 0x180efdcfa: xor rbx, r11
    rbx = t317;

    // 0x180efdcfd: imul rbx, r10
    rbx = t318;

    // 0x180efdd01: xor rbx, r8
    rbx = t319;

    // 0x180efdd25: sete r15b
    r15 = t320;

    // 0x180efdd3a: imul rcx, rsi
    rcx = t321;

    // 0x180efdd3e: add rcx, qword ptr [r12 + 0x50]
    rcx = t322;

    // 0x180efdd4a: mov rax, qword ptr [r12 + 8]
    rax = v9584;

    // 0x180efdd53: mov rax, qword ptr [r12 + 0x38]
    rax = v9597;

    // 0x180efdd5f: mov rax, qword ptr [r12 + 0x78]
    rax = v9304;

    // 0x180efdd68: mov rax, qword ptr [r12 + 0x80]
    rax = v9491;

    // 0x180efdd77: mov rax, qword ptr [r12 + 0xb8]
    rax = v9519;

    // 0x180efdd86: mov rax, qword ptr [r12 + 0xc8]
    rax = v9683;

    // 0x180efdd95: mov rax, qword ptr [r12 + 0x170]
    rax = v10328;

    // 0x180efddbf: mov r14, qword ptr [r12]
    r14 = v9571;

    // 0x180efdddd: mov r10, qword ptr [rbp - 0x18]
    r10 = v10683;

    // 0x180efdde4: mov rax, r9
    rax = v10775;

    // 0x180efddf7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10736;

    // 0x180efddff: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v10681;

    // 0x180efde09: add rcx, r8
    rcx = v11853;

    // 0x180efde16: mov rax, r10
    rax = v11816;

    // 0x180efde3b: mov r13, r10
    r13 = v11893;

    // 0x180efde4b: mov rsi, rax
    rsi = v11871;

    // 0x180efde4e: mov r8, r9
    r8 = v10775;

    // 0x180efde68: add rcx, r10
    rcx = v11951;

    // 0x180efde88: mov r8, r9
    r8 = v10775;

    // 0x180efdea2: add rcx, r10
    rcx = v12021;

    // 0x180efdecf: mov rcx, r9
    rcx = v10775;

    // 0x180efdee9: add r8, r10
    r8 = v12094;

    // 0x180efdf0f: mov r10, r9
    r10 = v10775;

    // 0x180efdf29: add r8, r11
    r8 = v12166;

    // 0x180efdf58: mov r10, r9
    r10 = v10775;

    // 0x180efdf72: add r8, r11
    r8 = v12241;

    // 0x180efdf90: mov r10, r9
    r10 = v10775;

    // 0x180efdfaa: add r8, r11
    r8 = v12303;

    // 0x180efdfc9: mov r10, r9
    r10 = v10775;

    // 0x180efdfe3: add r8, r11
    r8 = v12359;

    // 0x180efe008: mov r10, r9
    r10 = v10775;

    // 0x180efe022: add r8, r11
    r8 = v12432;

    // 0x180efe040: mov r8, r9
    r8 = v10775;

    // 0x180efe05a: add r10, r11
    r10 = v12494;

    // 0x180efe06a: mov r8, r9
    r8 = v10775;

    // 0x180efe081: mov r13, rdx
    r13 = v11845;

    // 0x180efe087: add r11, rbx
    r11 = v12545;

    // 0x180efe08a: mov edx, dword ptr [rbp - 0x44]
    rdx = t323;

    // 0x180efe08d: mov eax, edx
    rax = t323;

    // 0x180efe08f: and eax, r15d
    rax = t324;

    // 0x180efe099: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11370;

    // 0x180efe09d: imul rdx, rax
    rdx = t325;

    // 0x180efe0a5: add r14, rdx
    r14 = t326;

    // 0x180efe0fa: mov r14, qword ptr [rbp - 0x60]
    r14 = v11674;

    // 0x180efe0fe: mov r10, r14
    r10 = v12679;

    // 0x180efe101: and r10, r13
    r10 = t327;

    // 0x180efe104: lea r15, [r14 + 0x20]
    r15 = t328;

    // 0x180efe108: and r15, r13
    r15 = t329;

    // 0x180efe10b: shr r14, 0x29
    r14 = t330;

    // 0x180efe119: mov r12d, r14d
    r12 = t331;

    // 0x180efe11c: adc r12d, 0
    r12 = t332;

    // 0x180efe120: add r15, rbx
    r15 = t333;

    // 0x180efe123: shl r12, 0x29
    r12 = t334;

    // 0x180efe127: add r15, r12
    r15 = t335;

    // 0x180efe12a: sub r15, rdi
    r15 = t336;

    // 0x180efe12d: sub r15, r9
    r15 = v12760;

    // 0x180efe133: add r8, r9
    r8 = v12776;

    // 0x180efe13a: mov rdi, rax
    rdi = v12669;

    // 0x180efe13d: add r8, r15
    r8 = v12784;

    // 0x180efe14a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11752;

    // 0x180efe14e: mov rbx, rdx
    rbx = v12808;

    // 0x180efe154: add rbx, rbx
    rbx = v12812;

    // 0x180efe157: add r9, rdx
    r9 = v12806;

    // 0x180efe15a: mov r15, r9
    r15 = v12827;

    // 0x180efe15d: sub r9, rbx
    r9 = v12827;

    // 0x180efe160: mov rax, rdx
    rax = v12808;

    // 0x180efe170: mov rsi, rdx
    rsi = v12808;

    // 0x180efe17e: mov rbx, rdx
    rbx = v12808;

    // 0x180efe1c8: mov rcx, rbx
    rcx = v12997;

    // 0x180efe1fb: mov rcx, r11
    rcx = v13034;

    // 0x180efe238: add r9, rcx
    r9 = v13061;

    // 0x180efe23e: mov rcx, rdi
    rcx = v12796;

    // 0x180efe249: add r9, qword ptr [rbp - 0xd8]
    r9 = v11914;

    // 0x180efe265: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11674;

    // 0x180efe269: sub rdx, rsi
    rdx = t337;

    // 0x180efe274: imul rax, rdx
    rax = v13177;

    // 0x180efe278: mov r12, qword ptr [rax + rsi]
    r12 = v3523;

    // 0x180efe283: mov rdi, rsi
    rdi = v13175;

    // 0x180efe286: sub rdi, rax
    rdi = t338;

    // 0x180efe289: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11237;

    // 0x180efe28d: imul rdi, rdx
    rdi = t339;

    // 0x180efe291: add rdi, rax
    rdi = t340;

    // 0x180efe294: sub r12, rdi
    r12 = t341;

    // 0x180efe297: mov r8, rdi
    r8 = v13220;

    // 0x180efe2aa: lea rcx, [rsi + 8]
    rcx = t342;

    // 0x180efe2ae: and rcx, r13
    rcx = t343;

    // 0x180efe2b4: adc r14d, 0
    r14 = t344;

    // 0x180efe2b8: shl r14, 0x29
    r14 = t345;

    // 0x180efe2bc: or r14, rcx
    r14 = t346;

    // 0x180efe2c9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11752;

    // 0x180efe2cd: mov r10, rsi
    r10 = v13306;

    // 0x180efe2d0: xor r10, r9
    r10 = v13304;

    // 0x180efe2d7: mov rcx, r10
    rcx = v13317;

    // 0x180efe2de: mov r13, r10
    r13 = v13317;

    // 0x180efe2f2: mov rbx, rsi
    rbx = v13306;

    // 0x180efe2f5: mov rdi, rsi
    rdi = v13306;

    // 0x180efe2f8: xor rbx, r11
    rbx = v13346;

    // 0x180efe2ff: mov rcx, rbx
    rcx = v13359;

    // 0x180efe306: mov r15, rbx
    r15 = v13359;

    // 0x180efe338: mov r11, rsi
    r11 = v13306;

    // 0x180efe33b: xor r11, r10
    r11 = v13426;

    // 0x180efe342: mov rcx, r11
    rcx = v13437;

    // 0x180efe349: mov rbx, r11
    rbx = v13437;

    // 0x180efe36e: sub rax, r14
    rax = t347;

    // 0x180efe373: or rcx, r9
    rcx = v13419;

    // 0x180efe383: mov r10, rsi
    r10 = v13306;

    // 0x180efe386: xor r10, r9
    r10 = v13528;

    // 0x180efe38d: mov rcx, r10
    rcx = v13539;

    // 0x180efe394: mov r11, r10
    r11 = v13539;

    // 0x180efe3c3: imul rax, rcx
    rax = v13504;

    // 0x180efe3c7: sub r14, r8
    r14 = t348;

    // 0x180efe3ca: add r14, rax
    r14 = t349;

    // 0x180efe3d7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10922;

    // 0x180efe3db: xor rsi, r9
    rsi = t350;

    // 0x180efe3de: imul rsi, r9
    rsi = t351;

    // 0x180efe3e2: mov rcx, rsi
    rcx = v13649;

    // 0x180efe3e5: shr rcx, 0x3c
    rcx = t352;

    // 0x180efe3e9: mov rax, rsi
    rax = v13649;

    // 0x180efe3ec: shr rax, 0x20
    rax = t353;

    // 0x180efe3f0: shr rax, cl
    rax = t354;

    // 0x180efe3f3: xor rax, rsi
    rax = t355;

    // 0x180efe3f6: imul rax, r9
    rax = t356;

    // 0x180efe3fa: xor rax, qword ptr [rbp - 0x28]
    rax = t357;

    // 0x180efe3fe: mov r8, qword ptr [rbp - 0x10]
    r8 = v12587;

    // 0x180efe402: sub rax, r8
    rax = t358;

    // 0x180efe40f: mov r10, rdi
    r10 = v13350;

    // 0x180efe412: mov r9, rdi
    r9 = v13350;

    // 0x180efe415: xor r9, rsi
    r9 = v13706;

    // 0x180efe41c: mov rcx, r9
    rcx = v13719;

    // 0x180efe423: mov rdi, r9
    rdi = v13719;

    // 0x180efe437: add rbx, rax
    rbx = t359;

    // 0x180efe44b: mov r9, r10
    r9 = v13708;

    // 0x180efe44e: xor r9, rax
    r9 = v13769;

    // 0x180efe455: mov rcx, r9
    rcx = v13780;

    // 0x180efe45c: mov rsi, r9
    rsi = v13780;

    // 0x180efe46d: sub r14, r12
    r14 = v13630;

    // 0x180efe475: imul rbx, rdx
    rbx = t360;

    // 0x180efe479: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10683;

    // 0x180efe47d: mov rax, qword ptr [rbp - 0x78]
    rax = v10736;

    // 0x180efe487: lea r9, [r8 + rbx]
    r9 = t361;

    // 0x180efe48b: mov r8, rbx
    r8 = v13832;

    // 0x180efe49c: sub r13, r9
    r13 = t362;

    // 0x180efe4c8: mov r12, r10
    r12 = v13708;

    // 0x180efe4cb: xor r10, rdi
    r10 = v13920;

    // 0x180efe4d2: mov rcx, r10
    rcx = v13931;

    // 0x180efe4d9: mov r11, r10
    r11 = v13931;

    // 0x180efe50c: mov r10, r12
    r10 = v13922;

    // 0x180efe50f: xor r10, rdi
    r10 = v13994;

    // 0x180efe516: mov rcx, r10
    rcx = v14005;

    // 0x180efe51d: mov r11, r10
    r11 = v14005;

    // 0x180efe55b: mov r10, r12
    r10 = v13922;

    // 0x180efe55e: xor r10, rdi
    r10 = v14094;

    // 0x180efe565: mov rcx, r10
    rcx = v14105;

    // 0x180efe56c: mov rax, r10
    rax = v14105;

    // 0x180efe580: sub rax, qword ptr [rbp - 0x10]
    rax = t363;

    // 0x180efe58b: lea rsi, [r8 + r13]
    rsi = v13860;

    // 0x180efe596: mov rcx, rax
    rcx = v14152;

    // 0x180efe599: sub rcx, rsi
    rcx = t364;

    // 0x180efe5a6: add r11, rcx
    r11 = t365;

    // 0x180efe5ba: add r13, r11
    r13 = v14224;

    // 0x180efe5bd: add r9, r13
    r9 = v13858;

    // 0x180efe5ca: sub rsi, r9
    rsi = t366;

    // 0x180efe5d7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v11674;

    // 0x180efe5db: mov r15, rdx
    r15 = v14256;

    // 0x180efe5de: xor r15, rbx
    r15 = t367;

    // 0x180efe5e1: imul r15, rbx
    r15 = t368;

    // 0x180efe5e5: mov rcx, r15
    rcx = v14267;

    // 0x180efe5e8: shr rcx, 0x3c
    rcx = t369;

    // 0x180efe5ec: mov r10, r15
    r10 = v14267;

    // 0x180efe5ef: shr r10, 0x20
    r10 = t370;

    // 0x180efe5f3: shr r10, cl
    r10 = t371;

    // 0x180efe600: mov r9, rdx
    r9 = v14256;

    // 0x180efe603: xor r9, r12
    r9 = t372;

    // 0x180efe606: imul r9, r12
    r9 = t373;

    // 0x180efe60a: mov rcx, r9
    rcx = v14307;

    // 0x180efe60d: shr rcx, 0x3c
    rcx = t374;

    // 0x180efe611: mov rax, r9
    rax = v14307;

    // 0x180efe614: shr rax, 0x20
    rax = t375;

    // 0x180efe618: shr rax, cl
    rax = t376;

    // 0x180efe61b: xor r10, r15
    r10 = t377;

    // 0x180efe61e: imul r10, rbx
    r10 = t378;

    // 0x180efe622: xor rax, r9
    rax = t379;

    // 0x180efe625: imul rax, r12
    rax = t380;

    // 0x180efe629: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10683;

    // 0x180efe63e: xor r10, rax
    r10 = t381;

    // 0x180efe64e: sete r12b
    r12 = t382;

    // 0x180efe660: mov r10, rdx
    r10 = v14256;

    // 0x180efe663: xor r10, r9
    r10 = t383;

    // 0x180efe666: imul r10, r9
    r10 = t384;

    // 0x180efe66a: mov rcx, r10
    rcx = v14418;

    // 0x180efe66d: shr rcx, 0x3c
    rcx = t385;

    // 0x180efe671: mov rbx, r10
    rbx = v14418;

    // 0x180efe674: shr rbx, 0x20
    rbx = t386;

    // 0x180efe678: shr rbx, cl
    rbx = t387;

    // 0x180efe67b: xor rbx, r10
    rbx = t388;

    // 0x180efe67e: imul rbx, r9
    rbx = t389;

    // 0x180efe682: xor rbx, rax
    rbx = t390;

    // 0x180efe692: sete r15b
    r15 = t391;

    // 0x180efe6a4: mov r10, rdx
    r10 = v14256;

    // 0x180efe6a7: xor r10, r9
    r10 = t392;

    // 0x180efe6aa: imul r10, r9
    r10 = t393;

    // 0x180efe6ae: mov rcx, r10
    rcx = v14492;

    // 0x180efe6b1: shr rcx, 0x3c
    rcx = t394;

    // 0x180efe6b5: mov rbx, r10
    rbx = v14492;

    // 0x180efe6b8: shr rbx, 0x20
    rbx = t395;

    // 0x180efe6bc: shr rbx, cl
    rbx = t396;

    // 0x180efe6bf: xor rbx, r10
    rbx = t397;

    // 0x180efe6c2: imul rbx, r9
    rbx = t398;

    // 0x180efe6c6: xor rbx, rax
    rbx = t399;

    // 0x180efe6d6: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13220;

    // 0x180efe6da: mov rdi, qword ptr [rbp - 0x90]
    rdi = v13249;

    // 0x180efe6e1: lea r8, [rcx + rdi]
    r8 = v14549;

    // 0x180efe6e5: sete dil
    rdi = t400;

    // 0x180efe6f7: mov r10, rdx
    r10 = v14256;

    // 0x180efe6fa: xor r10, r9
    r10 = t401;

    // 0x180efe6fd: imul r10, r9
    r10 = t402;

    // 0x180efe701: mov rcx, r10
    rcx = v14572;

    // 0x180efe704: shr rcx, 0x3c
    rcx = t403;

    // 0x180efe708: mov rbx, r10
    rbx = v14572;

    // 0x180efe70b: shr rbx, 0x20
    rbx = t404;

    // 0x180efe70f: shr rbx, cl
    rbx = t405;

    // 0x180efe71a: xor rbx, r10
    rbx = t406;

    // 0x180efe71d: imul rbx, r9
    rbx = t407;

    // 0x180efe721: xor rbx, rax
    rbx = t408;

    // 0x180efe724: mov r14, qword ptr [rbp - 0x10]
    r14 = v12587;

    // 0x180efe728: sub rbx, r14
    rbx = t409;

    // 0x180efe732: mov rax, rbx
    rax = v14634;

    // 0x180efe735: mov rbx, qword ptr [rbp - 0x88]
    rbx = v14171;

    // 0x180efe73c: sub rax, rbx
    rax = t410;

    // 0x180efe73f: sub rax, r11
    rax = v14657;

    // 0x180efe742: sub rax, rsi
    rax = v14665;

    // 0x180efe74f: add r8, rax
    r8 = t411;

    // 0x180efe75c: mov r9, qword ptr [rbp - 0x40]
    r9 = v11752;

    // 0x180efe760: xor r9, rax
    r9 = v14691;

    // 0x180efe767: mov rcx, r9
    rcx = v14702;

    // 0x180efe76e: mov r10, r9
    r10 = v14702;

    // 0x180efe783: sub r10, r14
    r10 = t412;

    // 0x180efe78a: mov rax, r10
    rax = v14749;

    // 0x180efe78d: sub rax, rbx
    rax = t413;

    // 0x180efe790: sub rax, r11
    rax = v14770;

    // 0x180efe793: and r15b, r12b
    r15 = t414;

    // 0x180efe796: and r15b, dil
    r15 = t415;

    // 0x180efe799: movzx ecx, r15b
    rcx = t416;

    // 0x180efe79d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v12796;

    // 0x180efe7a7: mov r11, rcx
    r11 = v14806;

    // 0x180efe7aa: sub rax, rsi
    rax = v14778;

    // 0x180efe7ad: sub rax, r8
    rax = v14819;

    // 0x180efe7ba: add rcx, rax
    rcx = t417;

    // 0x180efe7bd: mov r9, qword ptr [rbp - 0x38]
    r9 = v13832;

    // 0x180efe7c1: add r9, qword ptr [rbp - 0xe0]
    r9 = t418;

    // 0x180efe7c8: add r9, r13
    r9 = v14847;

    // 0x180efe7cb: add r9, rsi
    r9 = v14855;

    // 0x180efe7ce: add r9, r8
    r9 = v14863;

    // 0x180efe7d1: mov rax, qword ptr [rbp - 0x30]
    rax = v13600;

    // 0x180efe7db: mov rbx, rax
    rbx = v14881;

    // 0x180efe7e2: add r9, rcx
    r9 = v14871;

    // 0x180efe7f7: imul rcx, rdx
    rcx = t419;

    // 0x180efe7fb: mov r8, qword ptr [rbp - 0x68]
    r8 = v11237;

    // 0x180efe7ff: mov rsi, r8
    rsi = v14932;

    // 0x180efe802: imul rsi, rdx
    rsi = t420;

    // 0x180efe806: mov r14, rdx
    r14 = v14256;

    // 0x180efe813: mov rdx, rsi
    rdx = v14936;

    // 0x180efe816: imul rdx, r9
    rdx = t421;

    // 0x180efe81a: add rdx, rcx
    rdx = t422;

    // 0x180efe81d: imul rsi, rax
    rsi = t423;

    // 0x180efe825: imul rdi, r14
    rdi = t424;

    // 0x180efe829: mov r10, qword ptr [rbp - 0x18]
    r10 = v10683;

    // 0x180efe836: mov rax, r14
    rax = v14940;

    // 0x180efe839: shr rax, cl
    rax = t425;

    // 0x180efe83c: add rdi, rax
    rdi = t426;

    // 0x180efe83f: add rdi, rsi
    rdi = t427;

    // 0x180efe842: mov rcx, r9
    rcx = v14942;

    // 0x180efe845: imul rcx, r14
    rcx = t428;

    // 0x180efe849: add rcx, rsi
    rcx = t429;

    // 0x180efe84c: mov r9, qword ptr [rbp - 0x28]
    r9 = v13840;

    // 0x180efe854: add rdx, rdi
    rdx = v14950;

    // 0x180efe857: sub rcx, rdi
    rcx = v15018;

    // 0x180efe85a: mov r14, rbx
    r14 = v14892;

    // 0x180efe85d: or r14, r11
    r14 = v14817;

    // 0x180efe860: mov r12, r11
    r12 = v14817;

    // 0x180efe86a: mov r11, qword ptr [rbp - 0x98]
    r11 = v14367;

    // 0x180efe871: mov rsi, r11
    rsi = v15070;

    // 0x180efe874: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v14206;

    // 0x180efe87b: or rsi, rdi
    rsi = v15074;

    // 0x180efe87e: or rsi, r14
    rsi = v15050;

    // 0x180efe890: add rcx, rdx
    rcx = v15032;

    // 0x180efe8a4: mov rdx, r10
    rdx = v14968;

    // 0x180efe8c5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v11687;

    // 0x180efe8cc: sub rsi, rax
    rsi = t430;

    // 0x180efe8d5: or rcx, rdi
    rcx = v15190;

    // 0x180efe8dc: imul rcx, rsi
    rcx = v15180;

    // 0x180efe8e0: mov rdx, rbx
    rdx = v15148;

    // 0x180efe8e3: sub rdx, rax
    rdx = t431;

    // 0x180efe8e6: add rax, rcx
    rax = t432;

    // 0x180efe8e9: sub rdx, rcx
    rdx = t433;

    // 0x180efe8ec: sub rsi, rcx
    rsi = t434;

    // 0x180efe8f3: add rax, rdx
    rax = v15229;

    // 0x180efe8f6: mov rcx, rsi
    rcx = v15245;

    // 0x180efe8f9: sub rcx, rdx
    rcx = v15265;

    // 0x180efe900: add rcx, rax
    rcx = v15257;

    // 0x180efe948: mov rax, qword ptr [rbp - 0x20]
    rax = v11700;

    // 0x180efe94c: imul rcx, rax
    rcx = t435;

    // 0x180efe961: mov rsi, rax
    rsi = v15338;

    // 0x180efe964: imul rsi, r14
    rsi = t436;

    // 0x180efe96b: imul r14, rax
    r14 = t437;

    // 0x180efe96f: add r15, rsi
    r15 = t438;

    // 0x180efe972: imul r15, r8
    r15 = t439;

    // 0x180efe976: sub rsi, r15
    rsi = t440;

    // 0x180efe979: add rbx, rsi
    rbx = t441;

    // 0x180efe980: sub r14, r15
    r14 = t442;

    // 0x180efe983: sub r14, rbx
    r14 = v15406;

    // 0x180efe986: mov rax, r14
    rax = v15414;

    // 0x180efe98d: sub rsi, rbx
    rsi = v15386;

    // 0x180efe990: sub rsi, rax
    rsi = v15428;

    // 0x180efe993: mov r10, rax
    r10 = v15424;

    // 0x180efe996: mov rax, qword ptr [rbp - 0x50]
    rax = v14601;

    // 0x180efe99a: lea rdx, [rsi + rax]
    rdx = v15436;

    // 0x180efe9ac: mov r9, qword ptr [rbp - 0x40]
    r9 = v11752;

    // 0x180efe9b0: mov r8, r9
    r8 = v15456;

    // 0x180efe9b3: xor r8, rdi
    r8 = v15454;

    // 0x180efe9ba: mov rcx, r8
    rcx = v15467;

    // 0x180efe9c1: mov rax, r8
    rax = v15467;

    // 0x180efe9cb: add r10, rdx
    r10 = v15450;

    // 0x180efe9ce: mov r11, r10
    r11 = v15496;

    // 0x180efe9d5: sub rsi, rdx
    rsi = v15436;

    // 0x180efe9e9: mov r8, r9
    r8 = v15456;

    // 0x180efe9ec: xor r8, rdx
    r8 = v15536;

    // 0x180efe9f3: mov rcx, r8
    rcx = v15547;

    // 0x180efe9fa: mov rdi, r8
    rdi = v15547;

    // 0x180efea5c: mov rax, rcx
    rax = v15643;

    // 0x180efea62: add rax, rax
    rax = v15653;

    // 0x180efea65: add r9, rcx
    r9 = v15643;

    // 0x180efea68: mov r13, r9
    r13 = v15668;

    // 0x180efea6b: sub r9, rax
    r9 = v15668;

    // 0x180efea6e: mov rax, rcx
    rax = v15643;

    // 0x180efea7b: sub r14, r11
    r14 = v15414;

    // 0x180efea82: sub rsi, r14
    rsi = v15517;

    // 0x180efea85: mov r11, r10
    r11 = v15605;

    // 0x180efea95: mov rdx, r8
    rdx = v15624;

    // 0x180efeaa8: mov r12, rdi
    r12 = v15724;

    // 0x180efeabc: mov rdi, r9
    rdi = v15678;

    // 0x180efeadf: mov rdx, rcx
    rdx = v15824;

    // 0x180efeb09: mov rcx, r8
    rcx = v15869;

    // 0x180efeb2b: add rax, rsi
    rax = t443;

    // 0x180efeb2e: add r15, qword ptr [rbp - 0xf8]
    r15 = t444;

    // 0x180efeb35: add r15, rbx
    r15 = v15946;

    // 0x180efeb38: add r15, qword ptr [rbp - 0x20]
    r15 = v15954;

    // 0x180efeb3c: add r15, r14
    r15 = v15962;

    // 0x180efeb3f: mov r12, qword ptr [rbp - 0x30]
    r12 = v14881;

    // 0x180efeb47: add r15, rax
    r15 = v15970;

    // 0x180efeb58: mov r10, qword ptr [rbp - 0x18]
    r10 = v10683;

    // 0x180efeb76: mov rdx, qword ptr [rbp - 0x140]
    rdx = v11713;

    // 0x180efeb7d: imul rcx, rdx
    rcx = t445;

    // 0x180efeb8b: mov rax, rdx
    rax = v16026;

    // 0x180efeb8e: imul rax, rdi
    rax = t446;

    // 0x180efeb95: imul rdi, rdx
    rdi = t447;

    // 0x180efeb99: mov r15, qword ptr [rbp - 0x60]
    r15 = v11674;

    // 0x180efeb9d: lea r9, [rax + r15]
    r9 = t448;

    // 0x180efeba1: mov rbx, qword ptr [rbp - 0x68]
    rbx = v11237;

    // 0x180efeba5: imul r9, rbx
    r9 = t449;

    // 0x180efeba9: sub rax, r9
    rax = t450;

    // 0x180efebac: add rsi, rax
    rsi = t451;

    // 0x180efebaf: mov r13, qword ptr [rbp - 0x28]
    r13 = v13840;

    // 0x180efebb7: sub rdi, r9
    rdi = t452;

    // 0x180efebba: sub rdi, rsi
    rdi = v16083;

    // 0x180efebd1: mov r10, rdi
    r10 = v16091;

    // 0x180efebdc: add rdx, rax
    rdx = t453;

    // 0x180efebdf: sub rdx, rsi
    rdx = v16122;

    // 0x180efebe2: sub rdx, r10
    rdx = v16130;

    // 0x180efebef: add r11, rdx
    r11 = t454;

    // 0x180efec00: mov r14, qword ptr [rbp - 0x98]
    r14 = v14367;

    // 0x180efec0b: sub rax, rsi
    rax = v16061;

    // 0x180efec0e: sub rax, r10
    rax = v16168;

    // 0x180efec15: sub rax, r11
    rax = v16176;

    // 0x180efec18: sub rdi, r8
    rdi = v16091;

    // 0x180efec1b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v14817;

    // 0x180efec26: sub rax, rdi
    rax = v16186;

    // 0x180efec29: add rax, rdx
    rax = t455;

    // 0x180efec2c: add r9, rcx
    r9 = t456;

    // 0x180efec2f: add r9, rsi
    r9 = v16224;

    // 0x180efec32: add r9, r8
    r9 = v16232;

    // 0x180efec35: add r9, rdi
    r9 = v16240;

    // 0x180efec3c: mov r11, r12
    r11 = v15978;

    // 0x180efec3f: add r9, rax
    r9 = v16248;

    // 0x180efec47: mov rdx, r15
    rdx = v16051;

    // 0x180efec4a: and rdx, rax
    rdx = t457;

    // 0x180efec4d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v11739;

    // 0x180efec54: sub rdi, rdx
    rdi = t458;

    // 0x180efec57: mov rsi, qword ptr [rbp - 0x58]
    rsi = v15197;

    // 0x180efec5b: imul rsi, rdi
    rsi = v16283;

    // 0x180efec5f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v11726;

    // 0x180efec66: sub rcx, rdx
    rcx = t459;

    // 0x180efec69: lea rax, [rsi + rdx]
    rax = t460;

    // 0x180efec6d: sub rcx, rsi
    rcx = t461;

    // 0x180efec70: sub rdi, rsi
    rdi = t462;

    // 0x180efec77: add rax, rcx
    rax = v16307;

    // 0x180efec7a: sub rdi, rcx
    rdi = v16317;

    // 0x180efec85: add rdi, rax
    rdi = v16329;

    // 0x180efec8f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11752;

    // 0x180efec93: mov rdx, qword ptr [rbp - 0x130]
    rdx = v13093;

    // 0x180efec9a: add rcx, rdx
    rcx = v16370;

    // 0x180efec9d: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v12567;

    // 0x180efeca8: sub rdx, rdi
    rdx = v16370;

    // 0x180efecab: add rdx, qword ptr [rbp - 0x50]
    rdx = v14601;

    // 0x180efecaf: mov rax, rbx
    rax = v16055;

    // 0x180efecb2: or rax, r13
    rax = v16402;

    // 0x180efecb9: mov rax, rcx
    rax = v16372;

    // 0x180efecbc: sub rax, rdi
    rax = v16415;

    // 0x180efecbf: sub rax, rdx
    rax = v16417;

    // 0x180efecc7: add rdi, qword ptr [rbp - 0xd8]
    rdi = v11914;

    // 0x180efecce: add rdi, rdx
    rdi = v16411;

    // 0x180efecd1: add rdi, rax
    rdi = v16433;

    // 0x180efecdb: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v14206;

    // 0x180efece2: mov rcx, rbx
    rcx = v16472;

    // 0x180efece5: or rcx, r13
    rcx = v16077;

    // 0x180efece8: mov r8, qword ptr [rbp - 0x178]
    r8 = v10749;

    // 0x180efecfd: mov rax, rcx
    rax = v16485;

    // 0x180efed04: add rax, qword ptr [rbp - 0x160]
    rax = v11259;

    // 0x180efed1d: imul rdx, r8
    rdx = t463;

    // 0x180efed21: add rdx, qword ptr [rbp - 0x108]
    rdx = t464;

    // 0x180efed28: add rdx, rcx
    rdx = v16517;

    // 0x180efed2f: add rax, rdx
    rax = v16497;

    // 0x180efed32: sub rcx, rdx
    rcx = v16507;

    // 0x180efed35: imul rsi, r8
    rsi = t465;

    // 0x180efed43: imul rdi, r8
    rdi = t466;

    // 0x180efed47: add rsi, rcx
    rsi = v16553;

    // 0x180efed4a: add rdi, rcx
    rdi = v16559;

    // 0x180efed51: mov r15, r10
    r15 = v16202;

    // 0x180efed54: add rax, rsi
    rax = v16537;

    // 0x180efed57: sub rdi, rsi
    rdi = v16571;

    // 0x180efed5e: add rdi, rax
    rdi = v16585;

    // 0x180efed61: mov rcx, qword ptr [rbp - 0x150]
    rcx = v11778;

    // 0x180efed79: mov r10, qword ptr [rbp - 0x158]
    r10 = v11765;

    // 0x180efed93: mov al, byte ptr [rbp - 2]
    rax = t467;

    // 0x180efed96: and al, byte ptr [rbp - 1]
    rax = t468;

    // 0x180efed99: and al, byte ptr [rbp - 3]
    rax = t469;

    // 0x180efed9c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10683;

    // 0x180efeda3: movzx eax, al
    rax = t470;

    // 0x180efeda6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12796;

    // 0x180efedae: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10736;

    // 0x180efedd4: mov edx, dword ptr [rbp - 0xc4]
    rdx = t471;

    // 0x180efedda: and dl, byte ptr [rbp - 0x44]
    rdx = t472;

    // 0x180efeddf: mov rcx, qword ptr [rbp - 0x180]
    rcx = v11214;

    // 0x180efede6: or rcx, qword ptr [rbp - 0x188]
    rcx = t473;

    // 0x180efedf7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14905;

    // 0x180efedfb: lea rcx, [r14 + rcx + 0x23db6]
    rcx = t474;

    // 0x180efee03: mov r14, qword ptr [rbp - 0x138]
    r14 = v10644;

    // 0x180efee0d: mov r13, qword ptr [rbp - 0x88]
    r13 = v15116;

    // 0x180efee18: mov r13, qword ptr [rbp - 0xa8]
    r13 = v15279;

    // 0x180efee23: mov r12, qword ptr [rbp - 0x20]
    r12 = v15984;

    // 0x180efee32: mov r9, qword ptr [rbp - 0xb8]
    r9 = v16349;

    // 0x180efee40: mov r9, qword ptr [rbp - 0xb0]
    r9 = v16453;

    // 0x180efee55: mov r12, r14
    r12 = v16794;

    // 0x180efee58: setne al
    rax = t475;

    // 0x180efee5b: movzx edx, dl
    rdx = t476;

    // 0x180efee5e: and eax, edx
    rax = t477;

    // 0x180efee60: or eax, esi
    rax = t477;

    // 0x180efee69: add rdx, r10
    rdx = v16917;

    // 0x180efee6c: add rax, qword ptr [rbp - 0xe8]
    rax = v10852;

    // 0x180efee92: add rax, qword ptr [rbp - 0x110]
    rax = t478;

    // 0x180efee9d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v14634;

    // 0x180efeea4: sub rsi, rax
    rsi = v16986;

    // 0x180efeeb1: add rdx, rsi
    rdx = t479;

    // 0x180efeeb8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v14749;

    // 0x180efeebc: sub rdi, rax
    rdi = v17010;

    // 0x180efeebf: sub rdi, rdx
    rdi = v17012;

    // 0x180efeec2: mov r8, rdi
    r8 = v17020;

    // 0x180efeecf: add rdi, r8
    rdi = t480;

    // 0x180efeed2: add rax, qword ptr [rbp - 0xe0]
    rax = v12602;

    // 0x180efeed9: add rax, rdx
    rax = v17040;

    // 0x180efeee6: add rdx, rax
    rdx = t481;

    // 0x180efeeed: add rdx, rdi
    rdx = v17058;

    // 0x180efef01: imul rdx, qword ptr [rbp - 0x68]
    rdx = t482;

    // 0x180efef10: add rax, rdx
    rax = t483;

    // 0x180efef18: sub rdx, rax
    rdx = v17091;

    // 0x180efef25: lea r8, [rdx + rdi]
    r8 = t484;

    // 0x180efef2d: sub rdx, r8
    rdx = v17109;

    // 0x180efef3a: add r9, rdx
    r9 = t485;

    // 0x180efef45: sub rdx, r9
    rdx = v17125;

    // 0x180efef48: add rdi, rdx
    rdi = t486;

    // 0x180efef4f: sub rdx, rdi
    rdx = v17147;

    // 0x180efef5c: add rdx, rsi
    rdx = t487;

    // 0x180efef63: add rax, qword ptr [rbp - 0x170]
    rax = v11655;

    // 0x180efef6a: add rax, r8
    rax = v17189;

    // 0x180efef6d: add rax, r9
    rax = v17197;

    // 0x180efef70: add rax, rdi
    rax = v17205;

    // 0x180efef73: add rax, rdx
    rax = v17213;

    // 0x180efef80: add rdx, rax
    rdx = t488;

    // 0x180efef83: add rdx, rcx
    rdx = t489;

    // 0x180efef8d: pop rbp
    rbp = v10654;

    // 0x18039f2bb: mov rsp, r12
    rsp = v16894;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v16807;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16820;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16833;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16262;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9519;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v16857;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9718;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9753;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9788;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9823;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16870;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v16605;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x29: xchg byte ptr [rbx + rdx + 0x23], cl
    rcx = t490;

    // 0x2d: pop rbx
    rbx = 0x0;
    rsp = 0x7fff001ff008;

    // 0x2e: movabs eax, dword ptr [0x6f]
    rax = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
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
    *(uint8_t*)0x7fff001fee7f = t498;
    *(uint8_t*)0x7fff001fee7e = t499;
    *(uint8_t*)0x7fff001fee7d = t500;
    *(uint8_t*)0x7fff001fee7c = t501;
    *(uint8_t*)0x7fff001fee7b = t502;
    *(uint8_t*)0x7fff001fee7a = t503;
    *(uint8_t*)0x7fff001fee79 = t504;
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
    *(uint8_t*)0x7fff001fee27 = t505;
    *(uint8_t*)0x7fff001fee26 = t506;
    *(uint8_t*)0x7fff001fee25 = t507;
    *(uint8_t*)0x7fff001fee24 = t508;
    *(uint8_t*)0x7fff001fee23 = t509;
    *(uint8_t*)0x7fff001fee22 = t510;
    *(uint8_t*)0x7fff001fee21 = t511;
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
    *(uint8_t*)0x7fff001feebf = t512;
    *(uint8_t*)0x7fff001feebe = t513;
    *(uint8_t*)0x7fff001feebd = t514;
    *(uint8_t*)0x7fff001feebc = t515;
    *(uint8_t*)0x7fff001feebb = t516;
    *(uint8_t*)0x7fff001feeba = t517;
    *(uint8_t*)0x7fff001feeb9 = t518;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t519;
    *(uint8_t*)0x7fff001feec6 = t520;
    *(uint8_t*)0x7fff001feec5 = t521;
    *(uint8_t*)0x7fff001feec4 = t522;
    *(uint8_t*)0x7fff001feec3 = t523;
    *(uint8_t*)0x7fff001feec2 = t524;
    *(uint8_t*)0x7fff001feec1 = t525;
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
    *(uint8_t*)0x7fff001feee7 = t526;
    *(uint8_t*)0x7fff001feee6 = t527;
    *(uint8_t*)0x7fff001feee5 = t528;
    *(uint8_t*)0x7fff001feee4 = t529;
    *(uint8_t*)0x7fff001feee3 = t530;
    *(uint8_t*)0x7fff001feee2 = t531;
    *(uint8_t*)0x7fff001feee1 = t532;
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
    *(uint8_t*)0x7fff001feeff = t533;
    *(uint8_t*)0x7fff001feefe = t534;
    *(uint8_t*)0x7fff001feefd = t535;
    *(uint8_t*)0x7fff001feefc = t536;
    *(uint8_t*)0x7fff001feefb = t537;
    *(uint8_t*)0x7fff001feefa = t538;
    *(uint8_t*)0x7fff001feef9 = t539;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t540;
    *(uint8_t*)0x7fff001fef0e = t541;
    *(uint8_t*)0x7fff001fef0d = t542;
    *(uint8_t*)0x7fff001fef0c = t543;
    *(uint8_t*)0x7fff001fef0b = t544;
    *(uint8_t*)0x7fff001fef0a = t545;
    *(uint8_t*)0x7fff001fef09 = t546;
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
    *(uint8_t*)0x7fff001fef37 = t547;
    *(uint8_t*)0x7fff001fef36 = t548;
    *(uint8_t*)0x7fff001fef35 = t549;
    *(uint8_t*)0x7fff001fef34 = t550;
    *(uint8_t*)0x7fff001fef33 = t551;
    *(uint8_t*)0x7fff001fef32 = t552;
    *(uint8_t*)0x7fff001fef31 = t553;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t554;
    *(uint8_t*)0x7fff001fef66 = t555;
    *(uint8_t*)0x7fff001fef65 = t556;
    *(uint8_t*)0x7fff001fef64 = t557;
    *(uint8_t*)0x7fff001fef63 = t558;
    *(uint8_t*)0x7fff001fef62 = t559;
    *(uint8_t*)0x7fff001fef61 = t560;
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
    *(uint8_t*)0x7fff001fef7f = t561;
    *(uint8_t*)0x7fff001fef7e = t562;
    *(uint8_t*)0x7fff001fef7d = t563;
    *(uint8_t*)0x7fff001fef7c = t564;
    *(uint8_t*)0x7fff001fef7b = t565;
    *(uint8_t*)0x7fff001fef7a = t566;
    *(uint8_t*)0x7fff001fef79 = t567;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t568;
    *(uint8_t*)0x7fff001fefbe = t569;
    *(uint8_t*)0x7fff001fefbd = t570;
    *(uint8_t*)0x7fff001fefbc = t571;
    *(uint8_t*)0x7fff001fefbb = t572;
    *(uint8_t*)0x7fff001fefba = t573;
    *(uint8_t*)0x7fff001fefb9 = t574;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803af0b4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ac9ef9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ac9f0a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180cc2f8d: push rbp
    *(uint8_t*)0x7fff001fee37 = t568;
    *(uint8_t*)0x7fff001fee36 = t569;
    *(uint8_t*)0x7fff001fee35 = t570;
    *(uint8_t*)0x7fff001fee34 = t571;
    *(uint8_t*)0x7fff001fee33 = t572;
    *(uint8_t*)0x7fff001fee32 = t573;
    *(uint8_t*)0x7fff001fee31 = t574;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180cc2fc3: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x180cc2fd1: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbccc27a73c4a4fc7;

    // 0x180cc2fe7: cmp r13, rax
    *(bytes<0>*)<sym> = 0xbccc27a73c4a4fc8;

    // 0x180cc2fee: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2853;

    // 0x180cc3012: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2870;

    // 0x180cc3035: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8d89e9267c59ff2f;

    // 0x180cc3048: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8d89e9267c59ff30;

    // 0x180cc3057: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t575;
    *(uint8_t*)0x7fff001fedde = t576;
    *(uint8_t*)0x7fff001feddd = t577;
    *(uint8_t*)0x7fff001feddc = t578;
    *(uint8_t*)0x7fff001feddb = t579;
    *(uint8_t*)0x7fff001fedda = t580;
    *(uint8_t*)0x7fff001fedd9 = t581;
    *(uint64_t*)0x7fff001fedd8 = v2942;

    // 0x180cc306b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t582;
    *(uint8_t*)0x7fff001fee16 = t583;
    *(uint8_t*)0x7fff001fee15 = t584;
    *(uint8_t*)0x7fff001fee14 = t585;
    *(uint8_t*)0x7fff001fee13 = t586;
    *(uint8_t*)0x7fff001fee12 = t587;
    *(uint8_t*)0x7fff001fee11 = t588;
    *(uint64_t*)0x7fff001fee10 = v2959;

    // 0x180cc307a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t589;
    *(uint8_t*)0x7fff001fee06 = t590;
    *(uint8_t*)0x7fff001fee05 = t591;
    *(uint8_t*)0x7fff001fee04 = t592;
    *(uint8_t*)0x7fff001fee03 = t593;
    *(uint8_t*)0x7fff001fee02 = t594;
    *(uint8_t*)0x7fff001fee01 = t595;
    *(uint64_t*)0x7fff001fee00 = v2986;

    // 0x180cc307e: cmp rdx, rsi
    *(bytes<0>*)<sym> = t596;

    // 0x180cc3081: mov esi, r8d
    *(bytes<0>*)<sym> = t597;

    // 0x180cc3084: adc esi, 0
    *(bytes<0>*)<sym> = t598;

    // 0x180cc30b9: mov qword ptr [rbp - 0x158], rdi
    *(uint64_t*)0x7fff001fecd8 = v3099;

    // 0x180cc30dc: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3095;

    // 0x180cc30e6: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3153;

    // 0x180cc314d: cmp rcx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc3155: cmp r14, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc3192: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3419;

    // 0x180cc319e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t599;
    *(uint8_t*)0x7fff001fedbe = t600;
    *(uint8_t*)0x7fff001fedbd = t601;
    *(uint8_t*)0x7fff001fedbc = t602;
    *(uint8_t*)0x7fff001fedbb = t603;
    *(uint8_t*)0x7fff001fedba = t604;
    *(uint8_t*)0x7fff001fedb9 = t605;
    *(uint64_t*)0x7fff001fedb8 = v3432;

    // 0x180cc31a7: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x7f;
    *(uint8_t*)0x7fff001fec72 = 0xff;
    *(uint8_t*)0x7fff001fec71 = 0xb6;
    *(uint64_t*)0x7fff001fec70 = v3445;

    // 0x180cc31b3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t606;
    *(uint8_t*)0x7fff001fedb6 = t607;
    *(uint8_t*)0x7fff001fedb5 = t608;
    *(uint8_t*)0x7fff001fedb4 = t609;
    *(uint8_t*)0x7fff001fedb3 = t610;
    *(uint8_t*)0x7fff001fedb2 = t611;
    *(uint8_t*)0x7fff001fedb1 = t612;
    *(uint64_t*)0x7fff001fedb0 = v3458;

    // 0x180cc31bf: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t613;
    *(uint8_t*)0x7fff001fecbe = t614;
    *(uint8_t*)0x7fff001fecbd = t615;
    *(uint8_t*)0x7fff001fecbc = t616;
    *(uint8_t*)0x7fff001fecbb = t617;
    *(uint8_t*)0x7fff001fecba = t618;
    *(uint8_t*)0x7fff001fecb9 = t619;
    *(uint64_t*)0x7fff001fecb8 = v3471;

    // 0x180cc31ce: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t620;
    *(uint8_t*)0x7fff001fecae = t621;
    *(uint8_t*)0x7fff001fecad = t622;
    *(uint8_t*)0x7fff001fecac = t623;
    *(uint8_t*)0x7fff001fecab = t624;
    *(uint8_t*)0x7fff001fecaa = t625;
    *(uint8_t*)0x7fff001feca9 = t626;
    *(uint64_t*)0x7fff001feca8 = v3484;

    // 0x180cc31dd: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t627;
    *(uint8_t*)0x7fff001feca6 = t628;
    *(uint8_t*)0x7fff001feca5 = t629;
    *(uint8_t*)0x7fff001feca4 = t630;
    *(uint8_t*)0x7fff001feca3 = t631;
    *(uint8_t*)0x7fff001feca2 = t632;
    *(uint8_t*)0x7fff001feca1 = t633;
    *(uint64_t*)0x7fff001feca0 = v3497;

    // 0x180cc31ec: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t634;
    *(uint8_t*)0x7fff001fecd6 = t635;
    *(uint8_t*)0x7fff001fecd5 = t636;
    *(uint8_t*)0x7fff001fecd4 = t637;
    *(uint8_t*)0x7fff001fecd3 = t638;
    *(uint8_t*)0x7fff001fecd2 = t639;
    *(uint8_t*)0x7fff001fecd1 = t640;
    *(uint64_t*)0x7fff001fecd0 = v3510;

    // 0x180cc31fb: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v3523;

    // 0x180cc320a: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t641;
    *(uint8_t*)0x7fff001fec8e = t642;
    *(uint8_t*)0x7fff001fec8d = t643;
    *(uint8_t*)0x7fff001fec8c = t644;
    *(uint8_t*)0x7fff001fec8b = t645;
    *(uint8_t*)0x7fff001fec8a = t646;
    *(uint8_t*)0x7fff001fec89 = t647;
    *(uint64_t*)0x7fff001fec88 = v3536;

    // 0x180cc3219: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t648;
    *(uint8_t*)0x7fff001fec86 = t649;
    *(uint8_t*)0x7fff001fec85 = t650;
    *(uint8_t*)0x7fff001fec84 = t651;
    *(uint8_t*)0x7fff001fec83 = t652;
    *(uint8_t*)0x7fff001fec82 = t653;
    *(uint8_t*)0x7fff001fec81 = t654;
    *(uint64_t*)0x7fff001fec80 = v3549;

    // 0x180cc3228: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t655;
    *(uint8_t*)0x7fff001fec7e = t656;
    *(uint8_t*)0x7fff001fec7d = t657;
    *(uint8_t*)0x7fff001fec7c = t658;
    *(uint8_t*)0x7fff001fec7b = t659;
    *(uint8_t*)0x7fff001fec7a = t660;
    *(uint8_t*)0x7fff001fec79 = t661;
    *(uint64_t*)0x7fff001fec78 = v3562;

    // 0x180cc3239: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x2f = 0x6f;
    *(uint8_t*)0x2e = 0xa1;
    *(uint8_t*)0x2d = 0x5b;
    *(uint8_t*)0x2c = 0x23;
    *(uint8_t*)0x2b = 0x13;
    *(uint8_t*)0x2a = 0x4c;
    *(uint8_t*)0x29 = 0x86;
    *(uint64_t*)0x28 = v3411;

    // 0x180cc3279: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3641;

    // 0x180cc32b8: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3705;

    // 0x180cc32f7: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3769;

    // 0x180cc3336: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v3833;

    // 0x180cc3375: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3897;

    // 0x180cc33a3: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3071;

    // 0x180cc33bb: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v3972;

    // 0x180cc33de: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3996;

    // 0x180cc3425: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3085;

    // 0x180cc3459: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x180cc346a: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4119;

    // 0x180cc3480: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4136;

    // 0x180cc3488: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4204;

    // 0x180cc348e: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc34b5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4289;

    // 0x180cc34bf: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc34c8: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc34f9: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x180cc353c: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4467;

    // 0x180cc3561: cmp rdx, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t662;

    // 0x180cc3569: adc r14d, 0
    *(bytes<0>*)<sym> = t663;

    // 0x180cc3604: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v4687;

    // 0x180cc3615: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4632;

    // 0x180cc3626: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4736;

    // 0x180cc367e: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v4840;

    // 0x180cc3693: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4862;

    // 0x180cc36e8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4958;

    // 0x180cc36f6: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc371b: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc3722: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc3747: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v5157;

    // 0x180cc3760: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5185;

    // 0x180cc3788: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t664;
    *(uint8_t*)0x7fff001fee16 = t665;
    *(uint8_t*)0x7fff001fee15 = t666;
    *(uint8_t*)0x7fff001fee14 = t667;
    *(uint8_t*)0x7fff001fee13 = t668;
    *(uint8_t*)0x7fff001fee12 = t669;
    *(uint8_t*)0x7fff001fee11 = t670;
    *(uint64_t*)0x7fff001fee10 = v5219;

    // 0x180cc378c: mov eax, edx
    *(bytes<0>*)<sym> = t671;

    // 0x180cc378e: shr eax, 1
    *(bytes<0>*)<sym> = t672;

    // 0x180cc3790: xor eax, r8d
    *(bytes<0>*)<sym> = t673;

    // 0x180cc3793: xor eax, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x180cc37a3: mov ecx, edi
    *(bytes<0>*)<sym> = t675;

    // 0x180cc37a8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t676;
    *(uint8_t*)0x7fff001fedf6 = t677;
    *(uint8_t*)0x7fff001fedf5 = t678;
    *(uint8_t*)0x7fff001fedf4 = t679;
    *(uint8_t*)0x7fff001fedf3 = t680;
    *(uint8_t*)0x7fff001fedf2 = t681;
    *(uint8_t*)0x7fff001fedf1 = t682;
    *(uint64_t*)0x7fff001fedf0 = v5266;

    // 0x180cc37ac: xor ecx, edx
    *(bytes<0>*)<sym> = t683;

    // 0x180cc37b4: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t684;
    *(uint8_t*)0x7fff001fedee = t685;
    *(uint8_t*)0x7fff001feded = t686;
    *(uint8_t*)0x7fff001fedec = t687;
    *(uint8_t*)0x7fff001fedeb = t688;
    *(uint8_t*)0x7fff001fedea = t689;
    *(uint8_t*)0x7fff001fede9 = t690;
    *(uint64_t*)0x7fff001fede8 = v5275;

    // 0x180cc37b8: movzx ecx, cl
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x180cc37bb: shl ecx, 4
    *(bytes<0>*)<sym> = t693;

    // 0x180cc37be: xor ecx, eax
    *(bytes<0>*)<sym> = t694;

    // 0x180cc37c0: mov esi, edx
    *(bytes<0>*)<sym> = t671;

    // 0x180cc37c2: xor esi, edi
    *(bytes<0>*)<sym> = t695;

    // 0x180cc37c7: movzx esi, sil
    *(bytes<0>*)<sym> = t696;
    *(bytes<0>*)<sym> = t697;

    // 0x180cc37cb: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = t698;
    *(uint8_t*)0x7fff001fee1a = t699;
    *(uint8_t*)0x7fff001fee19 = t700;
    *(uint32_t*)0x7fff001fee18 = v5365;

    // 0x180cc37ce: shl esi, 4
    *(bytes<0>*)<sym> = t701;

    // 0x180cc37d1: xor esi, eax
    *(bytes<0>*)<sym> = t702;

    // 0x180cc37eb: and ecx, r11d
    *(bytes<0>*)<sym> = t703;

    // 0x180cc37ee: and r9d, r11d
    *(bytes<0>*)<sym> = t703;

    // 0x180cc37f1: and r15d, r11d
    *(bytes<0>*)<sym> = t703;

    // 0x180cc37fa: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5408;

    // 0x180cc3807: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc3811: mov eax, edx
    *(bytes<0>*)<sym> = t671;

    // 0x180cc3813: shr eax, 0xc
    *(bytes<0>*)<sym> = t704;

    // 0x180cc3816: mov ecx, edx
    *(bytes<0>*)<sym> = t671;

    // 0x180cc3818: shr ecx, 7
    *(bytes<0>*)<sym> = t705;

    // 0x180cc381b: xor ecx, eax
    *(bytes<0>*)<sym> = t706;

    // 0x180cc381d: mov esi, edx
    *(bytes<0>*)<sym> = t671;

    // 0x180cc381f: shr esi, 0x1d
    *(bytes<0>*)<sym> = t707;

    // 0x180cc3822: xor esi, ecx
    *(bytes<0>*)<sym> = t708;

    // 0x180cc382b: mov ecx, edx
    *(bytes<0>*)<sym> = t671;

    // 0x180cc382d: shr ecx, 0x18
    *(bytes<0>*)<sym> = t709;

    // 0x180cc3830: movzx edi, al
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x180cc3833: xor ecx, edi
    *(bytes<0>*)<sym> = t712;

    // 0x180cc3835: xor ecx, esi
    *(bytes<0>*)<sym> = t713;

    // 0x180cc3837: mov esi, edx
    *(bytes<0>*)<sym> = t671;

    // 0x180cc3839: shr esi, 0x10
    *(bytes<0>*)<sym> = t714;

    // 0x180cc383c: and esi, 7
    *(bytes<0>*)<sym> = t715;

    // 0x180cc383f: lea edi, [rdx + rdx]
    *(bytes<0>*)<sym> = t716;

    // 0x180cc3842: xor edi, esi
    *(bytes<0>*)<sym> = t717;

    // 0x180cc3844: mov r12d, edx
    *(bytes<0>*)<sym> = t671;

    // 0x180cc3847: shl r12d, 6
    *(bytes<0>*)<sym> = t718;

    // 0x180cc384b: xor r12d, edi
    *(bytes<0>*)<sym> = t719;

    // 0x180cc384e: xor r12d, ecx
    *(bytes<0>*)<sym> = t720;

    // 0x180cc3854: mov ecx, r10d
    *(bytes<0>*)<sym> = t721;

    // 0x180cc3857: shr ecx, 6
    *(bytes<0>*)<sym> = t722;

    // 0x180cc385a: xor ecx, eax
    *(bytes<0>*)<sym> = t723;

    // 0x180cc385c: mov ebx, r10d
    *(bytes<0>*)<sym> = t721;

    // 0x180cc385f: shr ebx, 0xa
    *(bytes<0>*)<sym> = t724;

    // 0x180cc3869: and eax, esi
    *(bytes<0>*)<sym> = t725;

    // 0x180cc386b: xor eax, ecx
    *(bytes<0>*)<sym> = t726;

    // 0x180cc386d: mov ecx, r10d
    *(bytes<0>*)<sym> = t721;

    // 0x180cc3870: shr ecx, 0x17
    *(bytes<0>*)<sym> = t727;

    // 0x180cc3873: mov esi, r10d
    *(bytes<0>*)<sym> = t721;

    // 0x180cc3876: shr esi, 0x1c
    *(bytes<0>*)<sym> = t728;

    // 0x180cc3879: xor esi, ecx
    *(bytes<0>*)<sym> = t729;

    // 0x180cc387b: mov edi, r10d
    *(bytes<0>*)<sym> = t721;

    // 0x180cc387e: shr edi, 0xf
    *(bytes<0>*)<sym> = t730;

    // 0x180cc3881: and edi, 0xf
    *(bytes<0>*)<sym> = t731;

    // 0x180cc3884: xor edi, esi
    *(bytes<0>*)<sym> = t732;

    // 0x180cc3886: xor edi, eax
    *(bytes<0>*)<sym> = t733;

    // 0x180cc3888: mov esi, r10d
    *(bytes<0>*)<sym> = t721;

    // 0x180cc388b: shl esi, 7
    *(bytes<0>*)<sym> = t734;

    // 0x180cc388e: lea eax, [rdx*4]
    *(bytes<0>*)<sym> = t735;

    // 0x180cc3895: xor eax, esi
    *(bytes<0>*)<sym> = t736;

    // 0x180cc3897: xor eax, edi
    *(bytes<0>*)<sym> = t737;

    // 0x180cc38ac: and r12d, r11d
    *(bytes<0>*)<sym> = t738;

    // 0x180cc38b1: and esi, r11d
    *(bytes<0>*)<sym> = t738;

    // 0x180cc38b6: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc38c2: and r11d, edx
    *(bytes<0>*)<sym> = t739;

    // 0x180cc38c5: shl edx, 0xb
    *(bytes<0>*)<sym> = t740;

    // 0x180cc38c8: or edx, r15d
    *(bytes<0>*)<sym> = t741;

    // 0x180cc38cb: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t742;
    *(uint8_t*)0x7fff001fed16 = t743;
    *(uint8_t*)0x7fff001fed15 = t744;
    *(uint8_t*)0x7fff001fed14 = t745;
    *(uint8_t*)0x7fff001fed13 = t746;
    *(uint8_t*)0x7fff001fed12 = t747;
    *(uint8_t*)0x7fff001fed11 = t748;
    *(uint64_t*)0x7fff001fed10 = v5638;

    // 0x180cc38d2: mov r15d, r10d
    *(bytes<0>*)<sym> = t721;

    // 0x180cc38d5: shr r15d, 9
    *(bytes<0>*)<sym> = t749;

    // 0x180cc38d9: xor r15d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t750;

    // 0x180cc38dd: mov r9d, r10d
    *(bytes<0>*)<sym> = t721;

    // 0x180cc38e0: shr r9d, 0x16
    *(bytes<0>*)<sym> = t751;

    // 0x180cc38e4: xor r9d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t752;

    // 0x180cc38e8: xor r9d, r15d
    *(bytes<0>*)<sym> = t753;

    // 0x180cc38fc: xor ecx, ebx
    *(bytes<0>*)<sym> = t754;

    // 0x180cc38fe: xor r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t755;

    // 0x180cc3902: xor r8d, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x180cc390a: and r8d, ecx
    *(bytes<0>*)<sym> = t757;

    // 0x180cc3910: shl ecx, 9
    *(bytes<0>*)<sym> = t758;

    // 0x180cc3913: or r8d, ecx
    *(bytes<0>*)<sym> = t759;

    // 0x180cc391c: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc392b: cmp r12w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc3936: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc393f: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc3958: shl r8d, 0x16
    *(bytes<0>*)<sym> = t760;

    // 0x180cc395c: and edx, 0x3fffff
    *(bytes<0>*)<sym> = t761;

    // 0x180cc3962: or edx, r8d
    *(bytes<0>*)<sym> = t762;

    // 0x180cc3965: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = t763;
    *(uint8_t*)0x7fff001fedfe = t764;
    *(uint8_t*)0x7fff001fedfd = t765;
    *(uint8_t*)0x7fff001fedfc = t766;
    *(uint32_t*)0x7fff001fedfc = v6164;

    // 0x180cc3a94: cmp r9, rax
    *(bytes<0>*)<sym> = t767;

    // 0x180cc3a9b: and r11d, esi
    *(bytes<0>*)<sym> = t768;

    // 0x180cc3b1f: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6660;

    // 0x180cc3b65: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v6740;

    // 0x180cc3b7d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6766;

    // 0x180cc3b9a: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t769;
    *(uint8_t*)0x7fff001fee16 = t770;
    *(uint8_t*)0x7fff001fee15 = t771;
    *(uint8_t*)0x7fff001fee14 = t772;
    *(uint8_t*)0x7fff001fee13 = t773;
    *(uint8_t*)0x7fff001fee12 = t774;
    *(uint8_t*)0x7fff001fee11 = t775;
    *(uint64_t*)0x7fff001fee10 = v6804;

    // 0x180cc3bb7: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v6551;

    // 0x180cc3bf2: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v6917;

    // 0x180cc3c2a: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v6979;

    // 0x180cc3c42: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t776;
    *(uint8_t*)0x7fff001fedee = t777;
    *(uint8_t*)0x7fff001feded = t778;
    *(uint8_t*)0x7fff001fedec = t779;
    *(uint8_t*)0x7fff001fedeb = t780;
    *(uint8_t*)0x7fff001fedea = t781;
    *(uint8_t*)0x7fff001fede9 = t782;
    *(uint64_t*)0x7fff001fede8 = v7019;

    // 0x180cc3d50: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x312cdef3081a53a5;

    // 0x180cc3d63: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7349;

    // 0x180cc3d96: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v7420;

    // 0x180cc3df8: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v7539;

    // 0x180cc3e0b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7568;

    // 0x180cc3e8e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7727;

    // 0x180cc3ea5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1590596b98dccdce;

    // 0x180cc3eea: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3c5be67f997902a1;

    // 0x180cc3f2a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf9b99b7bf13da232;

    // 0x180cc3f6c: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v7998;

    // 0x180cc3fb7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t783;
    *(uint8_t*)0x7fff001fee16 = t784;
    *(uint8_t*)0x7fff001fee15 = t785;
    *(uint8_t*)0x7fff001fee14 = t786;
    *(uint8_t*)0x7fff001fee13 = t787;
    *(uint8_t*)0x7fff001fee12 = t788;
    *(uint8_t*)0x7fff001fee11 = t789;
    *(uint64_t*)0x7fff001fee10 = v8116;

    // 0x180cc3fe5: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v8171;

    // 0x180cc3ff6: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v8198;

    // 0x180cc3ffd: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v7945;

    // 0x180cc4008: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t790;
    *(uint8_t*)0x7fff001fedde = t791;
    *(uint8_t*)0x7fff001feddd = t792;
    *(uint8_t*)0x7fff001feddc = t793;
    *(uint8_t*)0x7fff001feddb = t794;
    *(uint8_t*)0x7fff001fedda = t795;
    *(uint8_t*)0x7fff001fedd9 = t796;
    *(uint64_t*)0x7fff001fedd8 = v8231;

    // 0x180cc4037: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v8287;

    // 0x180cc4093: mov esi, edx
    *(bytes<0>*)<sym> = t797;

    // 0x180cc4095: shl esi, cl
    *(bytes<0>*)<sym> = t798;

    // 0x180cc409d: xor esi, edx
    *(bytes<0>*)<sym> = t799;

    // 0x180cc40aa: shr edi, cl
    *(bytes<0>*)<sym> = t800;

    // 0x180cc40ac: xor edi, esi
    *(bytes<0>*)<sym> = t801;

    // 0x180cc40b9: shl esi, cl
    *(bytes<0>*)<sym> = t802;

    // 0x180cc40bb: xor esi, edi
    *(bytes<0>*)<sym> = t803;

    // 0x180cc40c6: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t804;
    *(uint8_t*)0x7fff001fedbe = t805;
    *(uint8_t*)0x7fff001fedbd = t806;
    *(uint8_t*)0x7fff001fedbc = t807;
    *(uint8_t*)0x7fff001fedbb = t808;
    *(uint8_t*)0x7fff001fedba = t809;
    *(uint8_t*)0x7fff001fedb9 = t810;
    *(uint64_t*)0x7fff001fedb8 = v8529;

    // 0x180cc4160: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t811;
    *(uint8_t*)0x7fff001fed7e = t812;
    *(uint8_t*)0x7fff001fed7d = t813;
    *(uint8_t*)0x7fff001fed7c = t814;
    *(uint8_t*)0x7fff001fed7b = t815;
    *(uint8_t*)0x7fff001fed7a = t816;
    *(uint8_t*)0x7fff001fed79 = t817;
    *(uint64_t*)0x7fff001fed78 = v8696;

    // 0x180cc4213: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8902;

    // 0x180cc42c3: cmp r13, rdx
    *(bytes<0>*)<sym> = v9132;

    // 0x180cc42cc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cc42e3: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001fed53 = t763;
    *(uint8_t*)0x7fff001fed52 = t764;
    *(uint8_t*)0x7fff001fed51 = t765;
    *(uint32_t*)0x7fff001fed50 = v6164;

    // 0x180cc443f: mov qword ptr [rsi], r11
    *(uint8_t*)0x7fff001fee47 = t818;
    *(uint8_t*)0x7fff001fee46 = t819;
    *(uint8_t*)0x7fff001fee45 = t820;
    *(uint8_t*)0x7fff001fee44 = t821;
    *(uint8_t*)0x7fff001fee43 = t822;
    *(uint8_t*)0x7fff001fee42 = t823;
    *(uint8_t*)0x7fff001fee41 = t824;
    *(uint64_t*)0x7fff001fee40 = v9571;

    // 0x180cc4446: mov qword ptr [rsi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t825;
    *(uint8_t*)0x7fff001fee4e = t826;
    *(uint8_t*)0x7fff001fee4d = t827;
    *(uint8_t*)0x7fff001fee4c = t828;
    *(uint8_t*)0x7fff001fee4b = t829;
    *(uint8_t*)0x7fff001fee4a = t830;
    *(uint8_t*)0x7fff001fee49 = t831;
    *(uint64_t*)0x7fff001fee48 = v9584;

    // 0x180cc444e: mov qword ptr [rsi + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t832;
    *(uint8_t*)0x7fff001fee7e = t833;
    *(uint8_t*)0x7fff001fee7d = t834;
    *(uint8_t*)0x7fff001fee7c = t835;
    *(uint8_t*)0x7fff001fee7b = t836;
    *(uint8_t*)0x7fff001fee7a = t837;
    *(uint8_t*)0x7fff001fee79 = t838;
    *(uint64_t*)0x7fff001fee78 = v9597;

    // 0x180cc4452: mov qword ptr [rsi + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t839;
    *(uint8_t*)0x7fff001feebe = t840;
    *(uint8_t*)0x7fff001feebd = t841;
    *(uint8_t*)0x7fff001feebc = t842;
    *(uint8_t*)0x7fff001feebb = t843;
    *(uint8_t*)0x7fff001feeba = t844;
    *(uint8_t*)0x7fff001feeb9 = t845;
    *(uint64_t*)0x7fff001feeb8 = v9304;

    // 0x180cc4456: mov qword ptr [rsi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t846;
    *(uint8_t*)0x7fff001feec6 = t847;
    *(uint8_t*)0x7fff001feec5 = t848;
    *(uint8_t*)0x7fff001feec4 = t849;
    *(uint8_t*)0x7fff001feec3 = t850;
    *(uint8_t*)0x7fff001feec2 = t851;
    *(uint8_t*)0x7fff001feec1 = t852;
    *(uint64_t*)0x7fff001feec0 = v9491;

    // 0x180cc445d: mov qword ptr [rsi + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t853;
    *(uint8_t*)0x7fff001feefe = t854;
    *(uint8_t*)0x7fff001feefd = t855;
    *(uint8_t*)0x7fff001feefc = t856;
    *(uint8_t*)0x7fff001feefb = t857;
    *(uint8_t*)0x7fff001feefa = t858;
    *(uint8_t*)0x7fff001feef9 = t859;
    *(uint64_t*)0x7fff001feef8 = v9519;

    // 0x180cc4464: mov qword ptr [rsi + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9533;

    // 0x180cc4480: mov qword ptr [rsi + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t860;
    *(uint8_t*)0x7fff001fef0e = t861;
    *(uint8_t*)0x7fff001fef0d = t862;
    *(uint8_t*)0x7fff001fef0c = t863;
    *(uint8_t*)0x7fff001fef0b = t864;
    *(uint8_t*)0x7fff001fef0a = t865;
    *(uint8_t*)0x7fff001fef09 = t866;
    *(uint64_t*)0x7fff001fef08 = v9683;

    // 0x180cc449b: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t867;
    *(uint8_t*)0x7fff001fef36 = t868;
    *(uint8_t*)0x7fff001fef35 = t869;
    *(uint8_t*)0x7fff001fef34 = t870;
    *(uint8_t*)0x7fff001fef33 = t871;
    *(uint8_t*)0x7fff001fef32 = t872;
    *(uint8_t*)0x7fff001fef31 = t873;
    *(uint64_t*)0x7fff001fef30 = v9718;

    // 0x180cc44ba: mov qword ptr [rsi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9753;

    // 0x180cc44d9: mov qword ptr [rsi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t874;
    *(uint8_t*)0x7fff001fef66 = t875;
    *(uint8_t*)0x7fff001fef65 = t876;
    *(uint8_t*)0x7fff001fef64 = t877;
    *(uint8_t*)0x7fff001fef63 = t878;
    *(uint8_t*)0x7fff001fef62 = t879;
    *(uint8_t*)0x7fff001fef61 = t880;
    *(uint64_t*)0x7fff001fef60 = v9788;

    // 0x180cc44f8: mov qword ptr [rsi + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t881;
    *(uint8_t*)0x7fff001fef7e = t882;
    *(uint8_t*)0x7fff001fef7d = t883;
    *(uint8_t*)0x7fff001fef7c = t884;
    *(uint8_t*)0x7fff001fef7b = t885;
    *(uint8_t*)0x7fff001fef7a = t886;
    *(uint8_t*)0x7fff001fef79 = t887;
    *(uint64_t*)0x7fff001fef78 = v9823;

    // 0x180cc4511: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9846;

    // 0x180cc4553: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9894;

    // 0x180cc459a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9967;

    // 0x180cc45dc: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v10044;

    // 0x180cc45fc: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v10069;

    // 0x180cc4632: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10128;

    // 0x180cc4689: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10217;

    // 0x180cc46dd: mov qword ptr [r10 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v10328;

    // 0x180cc46fe: mov qword ptr [r10 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t888;
    *(uint8_t*)0x7fff001fefbe = t889;
    *(uint8_t*)0x7fff001fefbd = t890;
    *(uint8_t*)0x7fff001fefbc = t891;
    *(uint8_t*)0x7fff001fefbb = t892;
    *(uint8_t*)0x7fff001fefba = t893;
    *(uint8_t*)0x7fff001fefb9 = t894;
    *(uint64_t*)0x7fff001fefb8 = v10387;

    // 0x180cc4737: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10472;

    // 0x180cc475c: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x3f;
    *(uint8_t*)0x7fff001fefe6 = 0x95;
    *(uint8_t*)0x7fff001fefe5 = 0xc9;
    *(uint8_t*)0x7fff001fefe4 = 0x74;
    *(uint8_t*)0x7fff001fefe3 = 0x1e;
    *(uint8_t*)0x7fff001fefe2 = 0xcf;
    *(uint8_t*)0x7fff001fefe1 = 0x7e;
    *(uint64_t*)0x7fff001fefe0 = v10502;

    // 0x180cc477b: mov qword ptr [r10 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t895;
    *(uint8_t*)0x7fff001fefee = t896;
    *(uint8_t*)0x7fff001fefed = t897;
    *(uint8_t*)0x7fff001fefec = t898;
    *(uint8_t*)0x7fff001fefeb = t899;
    *(uint8_t*)0x7fff001fefea = t900;
    *(uint8_t*)0x7fff001fefe9 = t901;
    *(uint64_t*)0x7fff001fefe8 = v10533;

    // 0x180efd9e0: push rbp
    *(uint8_t*)0x7fff001fee37 = t902;
    *(uint8_t*)0x7fff001fee36 = t903;
    *(uint8_t*)0x7fff001fee35 = t904;
    *(uint8_t*)0x7fff001fee34 = t905;
    *(uint8_t*)0x7fff001fee33 = t906;
    *(uint8_t*)0x7fff001fee32 = t907;
    *(uint8_t*)0x7fff001fee31 = t908;
    *(uint64_t*)0x7fff001fee30 = v10654;

    // 0x180efda12: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x98a474f5cc3c7caf;

    // 0x180efda25: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x98a474f5cc3c7cb0;

    // 0x180efda28: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x18;
    *(uint8_t*)0x7fff001fee1e = 0x49;
    *(uint8_t*)0x7fff001fee1d = 0x32;
    *(uint8_t*)0x7fff001fee1c = 0xb8;
    *(uint8_t*)0x7fff001fee1b = 0xa1;
    *(uint8_t*)0x7fff001fee1a = 0xfd;
    *(uint8_t*)0x7fff001fee19 = 0xb7;
    *(uint64_t*)0x7fff001fee18 = v10683;

    // 0x180efda2f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10736;

    // 0x180efda3b: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t909;
    *(uint8_t*)0x7fff001fecbe = t910;
    *(uint8_t*)0x7fff001fecbd = t911;
    *(uint8_t*)0x7fff001fecbc = t912;
    *(uint8_t*)0x7fff001fecbb = t913;
    *(uint8_t*)0x7fff001fecba = t914;
    *(uint8_t*)0x7fff001fecb9 = t915;
    *(uint64_t*)0x7fff001fecb8 = v10749;

    // 0x180efda49: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v10681;

    // 0x180efda7d: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x3d;
    *(uint8_t*)0x7fff001feca6 = 0x9e;
    *(uint8_t*)0x7fff001feca5 = 0x73;
    *(uint8_t*)0x7fff001feca4 = 0x35;
    *(uint8_t*)0x7fff001feca3 = 0x5f;
    *(uint8_t*)0x7fff001feca2 = 0x60;
    *(uint8_t*)0x7fff001feca1 = 0x60;
    *(uint64_t*)0x7fff001feca0 = v10825;

    // 0x180efda93: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10852;

    // 0x180efdaa1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10871;

    // 0x180efdb3c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t916;
    *(uint8_t*)0x7fff001fedfe = t917;
    *(uint8_t*)0x7fff001fedfd = t918;
    *(uint8_t*)0x7fff001fedfc = t919;
    *(uint8_t*)0x7fff001fedfb = t920;
    *(uint8_t*)0x7fff001fedfa = t921;
    *(uint8_t*)0x7fff001fedf9 = t922;
    *(uint64_t*)0x7fff001fedf8 = v10922;

    // 0x180efdb65: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t923;
    *(uint8_t*)0x7fff001fee0e = t924;
    *(uint8_t*)0x7fff001fee0d = t925;
    *(uint8_t*)0x7fff001fee0c = t926;
    *(uint8_t*)0x7fff001fee0b = t927;
    *(uint8_t*)0x7fff001fee0a = t928;
    *(uint8_t*)0x7fff001fee09 = t929;
    *(uint64_t*)0x7fff001fee08 = v10967;

    // 0x180efdb7b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t930;
    *(uint8_t*)0x7fff001fecae = t931;
    *(uint8_t*)0x7fff001fecad = t932;
    *(uint8_t*)0x7fff001fecac = t933;
    *(uint8_t*)0x7fff001fecab = t934;
    *(uint8_t*)0x7fff001fecaa = t935;
    *(uint8_t*)0x7fff001feca9 = t936;
    *(uint64_t*)0x7fff001feca8 = v11134;

    // 0x180efdbc1: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t937;
    *(uint8_t*)0x7fff001fecb6 = t938;
    *(uint8_t*)0x7fff001fecb5 = t939;
    *(uint8_t*)0x7fff001fecb4 = t940;
    *(uint8_t*)0x7fff001fecb3 = t941;
    *(uint8_t*)0x7fff001fecb2 = t942;
    *(uint8_t*)0x7fff001fecb1 = t943;
    *(uint64_t*)0x7fff001fecb0 = v11214;

    // 0x180efdbd0: and ecx, ebx
    *(bytes<0>*)<sym> = t944;

    // 0x180efdbd5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t945;
    *(uint8_t*)0x7fff001fedce = t946;
    *(uint8_t*)0x7fff001fedcd = t947;
    *(uint8_t*)0x7fff001fedcc = t948;
    *(uint8_t*)0x7fff001fedcb = t949;
    *(uint8_t*)0x7fff001fedca = t950;
    *(uint8_t*)0x7fff001fedc9 = t951;
    *(uint64_t*)0x7fff001fedc8 = v11237;

    // 0x180efdc44: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t952;
    *(uint8_t*)0x7fff001fee26 = t953;
    *(uint8_t*)0x7fff001fee25 = t954;
    *(uint8_t*)0x7fff001fee24 = t955;
    *(uint8_t*)0x7fff001fee23 = t956;
    *(uint8_t*)0x7fff001fee22 = t957;
    *(uint8_t*)0x7fff001fee21 = t958;
    *(uint64_t*)0x7fff001fee20 = v11370;

    // 0x180efdc94: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t959;
    *(uint8_t*)0x7fff001fecd6 = t960;
    *(uint8_t*)0x7fff001fecd5 = t961;
    *(uint8_t*)0x7fff001fecd4 = t962;
    *(uint8_t*)0x7fff001fecd3 = t963;
    *(uint8_t*)0x7fff001fecd2 = t964;
    *(uint8_t*)0x7fff001fecd1 = t965;
    *(uint64_t*)0x7fff001fecd0 = v11259;

    // 0x180efdcd2: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t966;
    *(uint32_t*)0x7fff001fedec = t967;

    // 0x180efdd11: cmp rbx, rcx
    *(bytes<0>*)<sym> = t968;

    // 0x180efdd29: mov dword ptr [rbp - 0xc4], r15d
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t969;
    *(uint32_t*)0x7fff001fed6c = t970;

    // 0x180efdd43: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t971;
    *(uint8_t*)0x7fff001fecc6 = t972;
    *(uint8_t*)0x7fff001fecc5 = t973;
    *(uint8_t*)0x7fff001fecc4 = t974;
    *(uint8_t*)0x7fff001fecc3 = t975;
    *(uint8_t*)0x7fff001fecc2 = t976;
    *(uint8_t*)0x7fff001fecc1 = t977;
    *(uint64_t*)0x7fff001fecc0 = v11655;

    // 0x180efdd4f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t978;
    *(uint8_t*)0x7fff001fedd6 = t979;
    *(uint8_t*)0x7fff001fedd5 = t980;
    *(uint8_t*)0x7fff001fedd4 = t981;
    *(uint8_t*)0x7fff001fedd3 = t982;
    *(uint8_t*)0x7fff001fedd2 = t983;
    *(uint8_t*)0x7fff001fedd1 = t984;
    *(uint64_t*)0x7fff001fedd0 = v11674;

    // 0x180efdd58: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t985;
    *(uint8_t*)0x7fff001fed8e = t986;
    *(uint8_t*)0x7fff001fed8d = t987;
    *(uint8_t*)0x7fff001fed8c = t988;
    *(uint8_t*)0x7fff001fed8b = t989;
    *(uint8_t*)0x7fff001fed8a = t990;
    *(uint8_t*)0x7fff001fed89 = t991;
    *(uint64_t*)0x7fff001fed88 = v11687;

    // 0x180efdd64: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t992;
    *(uint8_t*)0x7fff001fee16 = t993;
    *(uint8_t*)0x7fff001fee15 = t994;
    *(uint8_t*)0x7fff001fee14 = t995;
    *(uint8_t*)0x7fff001fee13 = t996;
    *(uint8_t*)0x7fff001fee12 = t997;
    *(uint8_t*)0x7fff001fee11 = t998;
    *(uint64_t*)0x7fff001fee10 = v11700;

    // 0x180efdd70: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t999;
    *(uint8_t*)0x7fff001fecf6 = t1000;
    *(uint8_t*)0x7fff001fecf5 = t1001;
    *(uint8_t*)0x7fff001fecf4 = t1002;
    *(uint8_t*)0x7fff001fecf3 = t1003;
    *(uint8_t*)0x7fff001fecf2 = t1004;
    *(uint8_t*)0x7fff001fecf1 = t1005;
    *(uint64_t*)0x7fff001fecf0 = v11713;

    // 0x180efdd7f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t1006;
    *(uint8_t*)0x7fff001fecee = t1007;
    *(uint8_t*)0x7fff001feced = t1008;
    *(uint8_t*)0x7fff001fecec = t1009;
    *(uint8_t*)0x7fff001feceb = t1010;
    *(uint8_t*)0x7fff001fecea = t1011;
    *(uint8_t*)0x7fff001fece9 = t1012;
    *(uint64_t*)0x7fff001fece8 = v11726;

    // 0x180efdd8e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t1013;
    *(uint8_t*)0x7fff001fed7e = t1014;
    *(uint8_t*)0x7fff001fed7d = t1015;
    *(uint8_t*)0x7fff001fed7c = t1016;
    *(uint8_t*)0x7fff001fed7b = t1017;
    *(uint8_t*)0x7fff001fed7a = t1018;
    *(uint8_t*)0x7fff001fed79 = t1019;
    *(uint64_t*)0x7fff001fed78 = v11739;

    // 0x180efdd9d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11752;

    // 0x180efdda9: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11765;

    // 0x180efddb8: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11778;

    // 0x180efddcd: movdqu xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x180efde1c: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v11873;

    // 0x180efde37: mov qword ptr [r8 + rcx], r10
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v11893;

    // 0x180efde75: movdqu xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x180efdebd: mov word ptr [r8 + rcx], bx
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint16_t*)0x7fff001ff094 = 0x0;

    // 0x180efdefe: mov byte ptr [r10 + r8], cl
    *(uint8_t*)0x7fff001ff096 = 0x0;

    // 0x180efdf47: mov dword ptr [r11 + r8], r10d
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint32_t*)0x7fff001ff090 = 0x0;

    // 0x180efdf7f: mov qword ptr [r10 + r8], r13
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v11914;

    // 0x180efdfb7: mov word ptr [r10 + r8], bx
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint16_t*)0x7fff001ff0a8 = 0x0;

    // 0x180efdff0: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11914;

    // 0x180efdff7: mov qword ptr [r10 + r8], r13
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v11914;

    // 0x180efe02f: mov qword ptr [r10 + r8], r13
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v11914;

    // 0x180efe08a: mov edx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t967;

    // 0x180efe08f: and eax, r15d
    *(bytes<0>*)<sym> = t1020;

    // 0x180efe092: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1021;
    *(uint8_t*)0x7fff001fed86 = t1022;
    *(uint8_t*)0x7fff001fed85 = t1023;
    *(uint8_t*)0x7fff001fed84 = t1024;
    *(uint8_t*)0x7fff001fed83 = t1025;
    *(uint8_t*)0x7fff001fed82 = t1026;
    *(uint8_t*)0x7fff001fed81 = t1027;
    *(uint64_t*)0x7fff001fed80 = v12567;

    // 0x180efe0a1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t1028;
    *(uint8_t*)0x7fff001fee26 = t1029;
    *(uint8_t*)0x7fff001fee25 = t1030;
    *(uint8_t*)0x7fff001fee24 = t1031;
    *(uint8_t*)0x7fff001fee23 = t1032;
    *(uint8_t*)0x7fff001fee22 = t1033;
    *(uint8_t*)0x7fff001fee21 = t1034;
    *(uint64_t*)0x7fff001fee20 = v12587;

    // 0x180efe0a8: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t1035;
    *(uint8_t*)0x7fff001fed56 = t1036;
    *(uint8_t*)0x7fff001fed55 = t1037;
    *(uint8_t*)0x7fff001fed54 = t1038;
    *(uint8_t*)0x7fff001fed53 = t1039;
    *(uint8_t*)0x7fff001fed52 = t1040;
    *(uint8_t*)0x7fff001fed51 = t1041;
    *(uint64_t*)0x7fff001fed50 = v12602;

    // 0x180efe0dc: cmp rsi, r14
    *(bytes<0>*)<sym> = 0x9125b26b0d888308;

    // 0x180efe0ec: mov byte ptr [r14 + r10], cl
    *(uint8_t*)0x7fff001ff0f8 = 0x0;

    // 0x180efe10f: cmp r15, r10
    *(bytes<0>*)<sym> = t1042;

    // 0x180efe112: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v10644;

    // 0x180efe119: mov r12d, r14d
    *(bytes<0>*)<sym> = t1043;

    // 0x180efe11c: adc r12d, 0
    *(bytes<0>*)<sym> = t1044;

    // 0x180efe166: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12847;

    // 0x180efe177: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v12874;

    // 0x180efe185: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12894;

    // 0x180efe198: cmp r9, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x180efe1a2: cmp r15, rax
    *(bytes<0>*)<sym> = v12865;

    // 0x180efe1b4: mov byte ptr [r15 + r11], cl
    *(uint8_t*)0x7fff001ff118 = 0x0;

    // 0x180efe215: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4572915b4b;

    // 0x180efe22d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13093;

    // 0x180efe241: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12796;

    // 0x180efe25a: mov qword ptr [rax + r8], r9
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v13152;

    // 0x180efe29a: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t1045;
    *(uint8_t*)0x7fff001fede6 = t1046;
    *(uint8_t*)0x7fff001fede5 = t1047;
    *(uint8_t*)0x7fff001fede4 = t1048;
    *(uint8_t*)0x7fff001fede3 = t1049;
    *(uint8_t*)0x7fff001fede2 = t1050;
    *(uint8_t*)0x7fff001fede1 = t1051;
    *(uint64_t*)0x7fff001fede0 = v13220;

    // 0x180efe2a3: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v13249;

    // 0x180efe2b1: cmp rcx, r10
    *(bytes<0>*)<sym> = t1052;

    // 0x180efe2b4: adc r14d, 0
    *(bytes<0>*)<sym> = t1053;

    // 0x180efe35a: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v13395;

    // 0x180efe3b2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180efe3bf: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13600;

    // 0x180efe483: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13840;

    // 0x180efe48e: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t1054;
    *(uint8_t*)0x7fff001fedfe = t1055;
    *(uint8_t*)0x7fff001fedfd = t1056;
    *(uint8_t*)0x7fff001fedfc = t1057;
    *(uint8_t*)0x7fff001fedfb = t1058;
    *(uint8_t*)0x7fff001fedfa = t1059;
    *(uint8_t*)0x7fff001fedf9 = t1060;
    *(uint64_t*)0x7fff001fedf8 = v13832;

    // 0x180efe4b2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa42b2c014cf47898;

    // 0x180efe4b8: mov dword ptr [rbp - 0xc0], ebx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180efe4f7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x81f6143351c5bcad;

    // 0x180efe4fe: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180efe542: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x715912b43f08ca29;

    // 0x180efe54b: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x180efe584: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t1061;
    *(uint8_t*)0x7fff001fed26 = t1062;
    *(uint8_t*)0x7fff001fed25 = t1063;
    *(uint8_t*)0x7fff001fed24 = t1064;
    *(uint8_t*)0x7fff001fed23 = t1065;
    *(uint8_t*)0x7fff001fed22 = t1066;
    *(uint8_t*)0x7fff001fed21 = t1067;
    *(uint64_t*)0x7fff001fed20 = v14152;

    // 0x180efe58f: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t1068;
    *(uint8_t*)0x7fff001fedae = t1069;
    *(uint8_t*)0x7fff001fedad = t1070;
    *(uint8_t*)0x7fff001fedac = t1071;
    *(uint8_t*)0x7fff001fedab = t1072;
    *(uint8_t*)0x7fff001fedaa = t1073;
    *(uint8_t*)0x7fff001feda9 = t1074;
    *(uint64_t*)0x7fff001feda8 = v14171;

    // 0x180efe5af: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14206;

    // 0x180efe633: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14367;

    // 0x180efe64b: cmp r10, rcx
    *(bytes<0>*)<sym> = t1075;

    // 0x180efe652: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t1076;
    *(uint8_t*)0x7fff001fee2d = t1076;

    // 0x180efe68f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t1077;

    // 0x180efe696: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t1078;
    *(uint8_t*)0x7fff001fee2e = t1078;

    // 0x180efe6d3: cmp rbx, rcx
    *(bytes<0>*)<sym> = t1079;

    // 0x180efe6e9: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t1080;
    *(uint8_t*)0x7fff001fee2f = t1080;

    // 0x180efe716: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14601;

    // 0x180efe72b: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t1081;
    *(uint8_t*)0x7fff001feda6 = t1082;
    *(uint8_t*)0x7fff001feda5 = t1083;
    *(uint8_t*)0x7fff001feda4 = t1084;
    *(uint8_t*)0x7fff001feda3 = t1085;
    *(uint8_t*)0x7fff001feda2 = t1086;
    *(uint8_t*)0x7fff001feda1 = t1087;
    *(uint64_t*)0x7fff001feda0 = v14634;

    // 0x180efe786: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t1088;
    *(uint8_t*)0x7fff001fee26 = t1089;
    *(uint8_t*)0x7fff001fee25 = t1090;
    *(uint8_t*)0x7fff001fee24 = t1091;
    *(uint8_t*)0x7fff001fee23 = t1092;
    *(uint8_t*)0x7fff001fee22 = t1093;
    *(uint8_t*)0x7fff001fee21 = t1094;
    *(uint64_t*)0x7fff001fee20 = v14749;

    // 0x180efe799: movzx ecx, r15b
    *(bytes<0>*)<sym> = t1095;
    *(bytes<0>*)<sym> = t1096;

    // 0x180efe7de: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14881;

    // 0x180efe7e5: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t1097;
    *(uint8_t*)0x7fff001fedfe = t1098;
    *(uint8_t*)0x7fff001fedfd = t1099;
    *(uint8_t*)0x7fff001fedfc = t1100;
    *(uint8_t*)0x7fff001fedfb = t1101;
    *(uint8_t*)0x7fff001fedfa = t1102;
    *(uint8_t*)0x7fff001fedf9 = t1103;
    *(uint64_t*)0x7fff001fedf8 = v14905;

    // 0x180efe863: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14817;

    // 0x180efe881: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v15050;

    // 0x180efe888: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v15083;

    // 0x180efe893: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t1104;
    *(uint8_t*)0x7fff001fedae = t1105;
    *(uint8_t*)0x7fff001fedad = t1106;
    *(uint8_t*)0x7fff001fedac = t1107;
    *(uint8_t*)0x7fff001fedab = t1108;
    *(uint8_t*)0x7fff001fedaa = t1109;
    *(uint8_t*)0x7fff001feda9 = t1110;
    *(uint64_t*)0x7fff001feda8 = v15116;

    // 0x180efe8b7: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0xb4;
    *(uint8_t*)0x7fff001fed2e = 0xcd;
    *(uint8_t*)0x7fff001fed2d = 0x37;
    *(uint8_t*)0x7fff001fed2c = 0x70;
    *(uint8_t*)0x7fff001fed2b = 0xdd;
    *(uint8_t*)0x7fff001fed2a = 0xda;
    *(uint8_t*)0x7fff001fed29 = 0x6c;
    *(uint64_t*)0x7fff001fed28 = v15148;

    // 0x180efe8d8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v15197;

    // 0x180efe903: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t1111;
    *(uint8_t*)0x7fff001fed8e = t1112;
    *(uint8_t*)0x7fff001fed8d = t1113;
    *(uint8_t*)0x7fff001fed8c = t1114;
    *(uint8_t*)0x7fff001fed8b = t1115;
    *(uint8_t*)0x7fff001fed8a = t1116;
    *(uint8_t*)0x7fff001fed89 = t1117;
    *(uint64_t*)0x7fff001fed88 = v15279;

    // 0x180efe950: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t1118;
    *(uint8_t*)0x7fff001fed3e = t1119;
    *(uint8_t*)0x7fff001fed3d = t1120;
    *(uint8_t*)0x7fff001fed3c = t1121;
    *(uint8_t*)0x7fff001fed3b = t1122;
    *(uint8_t*)0x7fff001fed3a = t1123;
    *(uint8_t*)0x7fff001fed39 = t1124;
    *(uint64_t*)0x7fff001fed38 = v15340;

    // 0x180efe9d1: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v15496;

    // 0x180efeaaf: cmp r13, qword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = v15744;

    // 0x180efeac2: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180efeb10: cmp rax, r11
    *(bytes<0>*)<sym> = 0x15478dcb17;

    // 0x180efeb4a: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t1125;
    *(uint8_t*)0x7fff001fee16 = t1126;
    *(uint8_t*)0x7fff001fee15 = t1127;
    *(uint8_t*)0x7fff001fee14 = t1128;
    *(uint8_t*)0x7fff001fee13 = t1129;
    *(uint8_t*)0x7fff001fee12 = t1130;
    *(uint8_t*)0x7fff001fee11 = t1131;
    *(uint64_t*)0x7fff001fee10 = v15984;

    // 0x180efec88: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t1132;
    *(uint8_t*)0x7fff001fed7e = t1133;
    *(uint8_t*)0x7fff001fed7d = t1134;
    *(uint8_t*)0x7fff001fed7c = t1135;
    *(uint8_t*)0x7fff001fed7b = t1136;
    *(uint8_t*)0x7fff001fed7a = t1137;
    *(uint8_t*)0x7fff001fed79 = t1138;
    *(uint64_t*)0x7fff001fed78 = v16349;

    // 0x180efecd4: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16453;

    // 0x180efeda3: movzx eax, al
    *(bytes<0>*)<sym> = t1139;
    *(bytes<0>*)<sym> = t1140;

    // 0x180efedd4: mov edx, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t970;

    // 0x180efee0a: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t1141;
    *(uint8_t*)0x7fff001fee46 = t1142;
    *(uint8_t*)0x7fff001fee45 = t1143;
    *(uint8_t*)0x7fff001fee44 = t1144;
    *(uint8_t*)0x7fff001fee43 = t1145;
    *(uint8_t*)0x7fff001fee42 = t1146;
    *(uint8_t*)0x7fff001fee41 = t1147;
    *(uint64_t*)0x7fff001fee40 = v16792;

    // 0x180efee14: mov qword ptr [r14 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t1148;
    *(uint8_t*)0x7fff001fee4e = t1149;
    *(uint8_t*)0x7fff001fee4d = t1150;
    *(uint8_t*)0x7fff001fee4c = t1151;
    *(uint8_t*)0x7fff001fee4b = t1152;
    *(uint8_t*)0x7fff001fee4a = t1153;
    *(uint8_t*)0x7fff001fee49 = t1154;
    *(uint64_t*)0x7fff001fee48 = v16807;

    // 0x180efee1f: mov qword ptr [r14 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t1155;
    *(uint8_t*)0x7fff001fee7e = t1156;
    *(uint8_t*)0x7fff001fee7d = t1157;
    *(uint8_t*)0x7fff001fee7c = t1158;
    *(uint8_t*)0x7fff001fee7b = t1159;
    *(uint8_t*)0x7fff001fee7a = t1160;
    *(uint8_t*)0x7fff001fee79 = t1161;
    *(uint64_t*)0x7fff001fee78 = v16820;

    // 0x180efee27: mov qword ptr [r14 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t1162;
    *(uint8_t*)0x7fff001feebe = t1163;
    *(uint8_t*)0x7fff001feebd = t1164;
    *(uint8_t*)0x7fff001feebc = t1165;
    *(uint8_t*)0x7fff001feebb = t1166;
    *(uint8_t*)0x7fff001feeba = t1167;
    *(uint8_t*)0x7fff001feeb9 = t1168;
    *(uint64_t*)0x7fff001feeb8 = v16833;

    // 0x180efee2b: mov qword ptr [r14 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t1169;
    *(uint8_t*)0x7fff001feec6 = t1170;
    *(uint8_t*)0x7fff001feec5 = t1171;
    *(uint8_t*)0x7fff001feec4 = t1172;
    *(uint8_t*)0x7fff001feec3 = t1173;
    *(uint8_t*)0x7fff001feec2 = t1174;
    *(uint8_t*)0x7fff001feec1 = t1175;
    *(uint64_t*)0x7fff001feec0 = v16262;

    // 0x180efee39: mov qword ptr [r14 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t1176;
    *(uint8_t*)0x7fff001fef0e = t1177;
    *(uint8_t*)0x7fff001fef0d = t1178;
    *(uint8_t*)0x7fff001fef0c = t1179;
    *(uint8_t*)0x7fff001fef0b = t1180;
    *(uint8_t*)0x7fff001fef0a = t1181;
    *(uint8_t*)0x7fff001fef09 = t1182;
    *(uint64_t*)0x7fff001fef08 = v16857;

    // 0x180efee47: mov qword ptr [r14 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16870;

    // 0x180efee4e: mov qword ptr [r14 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t1183;
    *(uint8_t*)0x7fff001fefbe = t1184;
    *(uint8_t*)0x7fff001fefbd = t1185;
    *(uint8_t*)0x7fff001fefbc = t1186;
    *(uint8_t*)0x7fff001fefbb = t1187;
    *(uint8_t*)0x7fff001fefba = t1188;
    *(uint8_t*)0x7fff001fefb9 = t1189;
    *(uint64_t*)0x7fff001fefb8 = v16605;

    // 0x180efee5b: movzx edx, dl
    *(bytes<0>*)<sym> = t1190;
    *(bytes<0>*)<sym> = t1191;

    // 0x180efee5e: and eax, edx
    *(bytes<0>*)<sym> = t1192;

    // 0x180efee7a: mov qword ptr [r14 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v16942;

    // 0x180efee81: mov qword ptr [r14 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v16934;

    // 0x180efeef0: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1193;
    *(uint8_t*)0x7fff001fefde = t1194;
    *(uint8_t*)0x7fff001fefdd = t1195;
    *(uint8_t*)0x7fff001fefdc = t1196;
    *(uint8_t*)0x7fff001fefdb = t1197;
    *(uint8_t*)0x7fff001fefda = t1198;
    *(uint8_t*)0x7fff001fefd9 = t1199;
    *(uint64_t*)0x7fff001fefd8 = v17070;

    // 0x18039f2be: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x18039f2c3;

    // 0x18039f2cb: call qword ptr [rax + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x18039f2ce;

    // 0x29: xchg byte ptr [rbx + rdx + 0x23], cl
    *(uint8_t*)0x23 = t1200;
    *(uint8_t*)0x23 = t1200;

    // 0x3841: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
