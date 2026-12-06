# Devirtualized pseudocode — chain driver_140430cda

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140430cda` |
| seed | `0xd7eccc3f260a4dd4` |
| insns_emulated | `4000` |
| expected_insns | `1800` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2567c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1715 |
| raw mem_writes | 5895 |
| stmts after lifting | 3488 |
| constant-only writes before fold | 1745 |
| constant-only writes after fold  | 1745 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 1186 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2567e
```

## CSE common sub-expressions

```
    t1 = (v3742 & v3727)
    t2 = (v3740 >> 0x1e)
    t3 = (v3778 & v3727)
    t4 = (v3919 >> 0x3c)
    t5 = (v3905 & v3969)
    t6 = (v3996 >> 0x24)
    t7 = (v3884 >> 0x23)
    t8 = zext<?>(v4145)
    t9 = (v3907 & v4162)
   t10 = (v4179 << 0x24)
   t11 = (v4187 | v4164)
   t12 = (v4194 - v4214)
   t13 = (v4230 + v4222)
   t14 = (v5328 ^ v5326)
   t15 = (v5330 * v5326)
   t16 = (v5341 >> 0x3c)
   t17 = (v5350 >> 0x20)
   t18 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
   t19 = (v5359 ^ v5337)
   t20 = (v5375 ^ v5373)
   t21 = (v5377 * v5373)
   t22 = (v5388 >> 0x3c)
   t23 = (v5397 >> 0x20)
   t24 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
   t25 = (v5366 * v5326)
   t26 = (v5406 ^ v5384)
   t27 = (v5417 * v5373)
   t28 = (v5424 ^ v5413)
   t29 = (v5437 ^ v5435)
   t30 = (v5439 * v5435)
   t31 = (v5450 >> 0x3c)
   t32 = (v5459 >> 0x20)
   t33 = (v5461 >> (zext<64>(extract<7:0>(v5452)) & 0x3f))
   t34 = (v5475 ^ v5428)
   t35 = (v5468 ^ v5446)
   t36 = (v5484 * v5435)
   t37 = (v5491 ^ v5413)
   t38 = (v5502 ^ v5495)
   t39 = (v5504 | v5477)
   t40 = (v5520 ^ v5518)
   t41 = (v5522 * v5518)
   t42 = (v5533 >> 0x3c)
   t43 = (v5542 >> 0x20)
   t44 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
   t45 = (v5551 ^ v5529)
   t46 = (v5558 * v5518)
   t47 = (v5565 ^ v5413)
   t48 = (v5576 ^ v5569)
   t49 = (v5578 | v5511)
   t50 = concat(0x0, ((v5635 == 1) ? 0x1 : 0x0))
   t51 = (v4711 ^ v5641)
   t52 = (v5643 * v5641)
   t53 = (v5654 >> 0x3c)
   t54 = (v5663 >> 0x20)
   t55 = (v5665 >> (zext<64>(extract<7:0>(v5656)) & 0x3f))
   t56 = (v5672 ^ v5650)
   t57 = (v5699 * v5641)
   t58 = (v5706 ^ v5413)
   t59 = (v5728 - v5318)
   t60 = (v5788 + v5738)
   t61 = (v6350 - v6342)
   t62 = (v6272 - v6366)
   t63 = (v6394 - v6342)
   t64 = (v6425 + v6417)
   t65 = (v6526 - v6524)
   t66 = -(v6524)
   t67 = (v6524 + v6577)
   t68 = (v6583 - v6577)
   t69 = (v6528 - v6577)
   t70 = zext<?>(v6666)
   t71 = zext<?>(v6674)
   t72 = zext<?>(v6689)
   t73 = zext<?>(v6692)
   t74 = zext<?>(v6700)
   t75 = (v6724 >> 0x15)
   t76 = zext<?>(v6733)
   t77 = zext<?>(v6736)
   t78 = zext<?>(v6744)
   t79 = zext<?>(v6747)
   t80 = concat(0x0, (((~(v6781) & ~(v6785)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6814)
   t82 = (v6815 << 0x15)
   t83 = zext<?>(v6839)
   t84 = zext<?>(v6847)
   t85 = (v6664 >> 0x2a)
   t86 = zext<?>(v6862)
   t87 = zext<?>(v6865)
   t88 = zext<?>(v6887)
   t89 = zext<?>(v6890)
   t90 = concat(0x0, (((~(v6971) & ~(v6975)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v6996)
   t92 = zext<?>(v6999)
   t93 = zext<?>(v7008)
   t94 = concat(0x0, ((v7029 == 1) ? 0x1 : 0x0))
   t95 = (v7033 & v6832)
   t96 = zext<?>(v7042)
   t97 = zext<?>(v7045)
   t98 = zext<?>(v7053)
   t99 = zext<?>(v7071)
  t100 = zext<?>(v7087)
  t101 = zext<?>(v7096)
  t102 = (v7088 << 0x2a)
  t103 = (v7035 | v7104)
  t104 = (v7127 >> 0x3f)
  t105 = zext<?>(v7136)
  t106 = concat(extract<63:8>(v7137), extract<7:0>(v7129))
  t107 = concat(extract<63:8>(v7146), (extract<7:0>(v7146) ^ extract<7:0>(v7129)))
  t108 = concat(extract<63:8>(v7146), 0x0)
  t109 = concat(extract<63:8>(v7137), 0x1)
  t110 = concat(extract<63:8>(v7137), 0x0)
  t111 = concat(extract<63:8>(v7137), (extract<7:0>(v7146) ^ extract<7:0>(v7129)))
  t112 = concat(0x0, (((~(v7226) & ~(v7230)) == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, (((v7029 == 1) ? 0x1 : 0x0) & v6793))
  t114 = concat(0x0, ((((~(v6971) & ~(v6975)) == 1) ? 0x1 : 0x0) | (((v7029 == 1) ? 0x1 : 0x0) & v6793)))
  t115 = zext<?>(v7289)
  t116 = zext<?>(v7298)
  t117 = concat(extract<63:8>(v7260), ((v7312 == 1) ? 0x1 : 0x0))
  t118 = concat(extract<63:8>(v7260), (((v7312 == 1) ? 0x1 : 0x0) & ((((~(v6971) & ~(v6975)) == 1) ? 0x1 : 0x0) | (((v7029 == 1) ? 0x1 : 0x0) & v6793))))
  t119 = concat(extract<63:8>(v7260), ((((v7312 == 1) ? 0x1 : 0x0) & ((((~(v6971) & ~(v6975)) == 1) ? 0x1 : 0x0) | (((v7029 == 1) ? 0x1 : 0x0) & v6793))) | (((~(v7226) & ~(v7230)) == 1) ? 0x1 : 0x0)))
  t120 = concat(extract<63:8>(v7260), (((((v7312 == 1) ? 0x1 : 0x0) & ((((~(v6971) & ~(v6975)) == 1) ? 0x1 : 0x0) | (((v7029 == 1) ? 0x1 : 0x0) & v6793))) | (((~(v7226) & ~(v7230)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7146) ^ extract<7:0>(v7129))))
  t121 = zext<?>(v7338)
  t122 = (v7339 << 0x3f)
  t123 = ((extract<0:0>((v7111 >> 0x3f)) == 0) ? v7111 : (v7111 & (v7111 - 0x8000000000000000)))
  t124 = (v7349 | v7341)
  t125 = (v7521 - v7358)
  t126 = (v7531 + v7358)
  t127 = -(v7599)
  t128 = (v7609 + v7599)
  t129 = (v7634 - v7632)
  t130 = (v7651 + v7632)
  t131 = (v7692 - v7688)
  t132 = (v7708 + v7700)
  t133 = (v7678 - v7688)
  t134 = (v7852 + v5710)
  t135 = (v8714 >> 0x26)
  t136 = (v8725 * v8723)
  t137 = extract<127:64>((zext<?>(v8725) * 0x8973b94000000000))
  t138 = zext<?>(v8734)
  t139 = zext<?>(v8739)
  t140 = (v8754 & v8752)
  t141 = (v8756 * v8763)
  t142 = extract<127:64>((zext<?>(v8756) * 0x4ce0d5460625cee5))
  t143 = (v8765 + v8732)
  t144 = zext<?>(v8778)
  t145 = (v8770 + v8787)
  t146 = (v8791 & v8770)
  t147 = (v8793 + v8793)
  t148 = (v8789 - v8800)
  t149 = (v8818 >> 0x26)
  t150 = zext<?>(v8827)
  t151 = zext<?>(v8835)
  t152 = (v8843 & v8752)
  t153 = (v8808 & v8752)
  t154 = (v8770 >> 0x25)
  t155 = zext<?>(v8866)
  t156 = zext<?>(v8882)
  t157 = (v8810 & v8752)
  t158 = zext<?>(v8906)
  t159 = zext<?>(v8915)
  t160 = (v8916 << 0x26)
  t161 = (v8924 | v8891)
  t162 = (v8959 - v8957)
  t163 = (v8969 + v8961)
  t164 = (v9415 ^ v9411)
  t165 = (v9417 * v9411)
  t166 = (v9428 >> 0x3c)
  t167 = (v9437 >> 0x20)
  t168 = (v9439 >> (zext<64>(extract<7:0>(v9430)) & 0x3f))
  t169 = (v9446 ^ v9424)
  t170 = (v9473 * v9411)
  t171 = (v9486 ^ v9484)
  t172 = (v9488 * v9484)
  t173 = (v9499 >> 0x3c)
  t174 = (v9508 >> 0x20)
  t175 = (v9510 >> (zext<64>(extract<7:0>(v9501)) & 0x3f))
  t176 = (v9517 ^ v9495)
  t177 = (v9524 * v9484)
  t178 = (v9531 ^ v9480)
  t179 = (v9542 ^ v9535)
  t180 = (v9553 ^ v9551)
  t181 = (v9555 * v9551)
  t182 = (v9566 >> 0x3c)
  t183 = (v9575 >> 0x20)
  t184 = (v9577 >> (zext<64>(extract<7:0>(v9568)) & 0x3f))
  t185 = (v9584 ^ v9562)
  t186 = (v9591 * v9551)
  t187 = (v9598 ^ v9480)
  t188 = (v9609 ^ v9602)
  t189 = (v9611 | v9544)
  t190 = concat(extract<63:8>(v9602), ((v9676 == 1) ? 0x1 : 0x0))
  t191 = (v9682 ^ v9680)
  t192 = (v9684 * v9680)
  t193 = (v9695 >> 0x3c)
  t194 = (v9704 >> 0x20)
  t195 = (v9706 >> (zext<64>(extract<7:0>(v9697)) & 0x3f))
  t196 = (v9713 ^ v9691)
  t197 = (v9720 * v9680)
  t198 = concat(0x0, (0x1 & ((v9676 == 1) ? 0x1 : 0x0)))
  t199 = (v9727 ^ v9480)
  t200 = concat(0x0, ((v9760 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v9767)
  t202 = (v9772 ^ v9770)
  t203 = (v9774 * v9770)
  t204 = (v9785 >> 0x3c)
  t205 = (v9794 >> 0x20)
  t206 = (v9796 >> (zext<64>(extract<7:0>(v9787)) & 0x3f))
  t207 = zext<?>(v9810)
  t208 = (v9803 ^ v9781)
  t209 = (v9829 * v9770)
  t210 = (v9836 ^ v9480)
  t211 = (v9866 - v9858)
  t212 = (v9876 + v9868)
  t213 = (v9878 * v9811)
  t214 = (v9886 + v9858)
  t215 = (v9902 ^ v9898)
  t216 = (v9904 * v9898)
  t217 = (v9915 >> 0x3c)
  t218 = (v9924 >> 0x20)
  t219 = (v9926 >> (zext<64>(extract<7:0>(v9917)) & 0x3f))
  t220 = (v9933 ^ v9911)
  t221 = (v9949 ^ v9947)
  t222 = (v9951 * v9947)
  t223 = (v9962 >> 0x3c)
  t224 = (v9971 >> 0x20)
  t225 = (v9973 >> (zext<64>(extract<7:0>(v9964)) & 0x3f))
  t226 = (v9940 * v9898)
  t227 = (v9980 ^ v9958)
  t228 = (v9991 * v9947)
  t229 = (v9987 ^ v9998)
  t230 = (v10011 ^ v10009)
  t231 = (v10013 * v10009)
  t232 = (v10024 >> 0x3c)
  t233 = (v10033 >> 0x20)
  t234 = (v10035 >> (zext<64>(extract<7:0>(v10026)) & 0x3f))
  t235 = (v10049 ^ v10002)
  t236 = (v10042 ^ v10020)
  t237 = (v10071 * v10009)
  t238 = (v10078 ^ v9998)
  t239 = (v10089 ^ v10082)
  t240 = (v10131 - v9890)
  t241 = (v10160 | v10091)
  t242 = concat(extract<63:8>(v10091), ((v10167 == 1) ? 0x1 : 0x0))
  t243 = (v10173 ^ v10171)
  t244 = (v10175 * v10171)
  t245 = (v10186 >> 0x3c)
  t246 = (v10195 >> 0x20)
  t247 = (v10197 >> (zext<64>(extract<7:0>(v10188)) & 0x3f))
  t248 = concat(extract<63:8>(v10091), 0x0)
  t249 = (v10204 ^ v10182)
  t250 = (v10218 * v10171)
  t251 = (v10225 ^ v9998)
  t252 = (v10236 ^ v10229)
  t253 = concat(0x0, ((v10250 == 1) ? 0x1 : 0x0))
  t254 = (v10269 ^ v10267)
  t255 = (v10271 * v10267)
  t256 = (v10282 >> 0x3c)
  t257 = (v10291 >> 0x20)
  t258 = (v10293 >> (zext<64>(extract<7:0>(v10284)) & 0x3f))
  t259 = (v10300 ^ v10278)
  t260 = (v10327 * v10267)
  t261 = (v10334 ^ v9998)
  t262 = (v10338 - v9890)
  t263 = (v10376 ^ v10372)
  t264 = (v10378 * v10372)
  t265 = (v10389 >> 0x3c)
  t266 = (v10398 >> 0x20)
  t267 = (v10400 >> (zext<64>(extract<7:0>(v10391)) & 0x3f))
  t268 = (v10414 + v10364)
  t269 = (v10407 ^ v10385)
  t270 = (v10424 * v10372)
  t271 = (v10437 ^ v10435)
  t272 = (v10439 * v10435)
  t273 = (v10450 >> 0x3c)
  t274 = (v10459 >> 0x20)
  t275 = (v10461 >> (zext<64>(extract<7:0>(v10452)) & 0x3f))
  t276 = (v10468 ^ v10446)
  t277 = (v10475 * v10435)
  t278 = (v10431 ^ v10482)
  t279 = (v10493 ^ v10486)
  t280 = (v10504 ^ v10502)
  t281 = (v10506 * v10502)
  t282 = (v10517 >> 0x3c)
  t283 = (v10526 >> 0x20)
  t284 = (v10528 >> (zext<64>(extract<7:0>(v10519)) & 0x3f))
  t285 = (v10535 ^ v10513)
  t286 = (v10542 * v10502)
  t287 = (v10549 ^ v10482)
  t288 = (v10560 ^ v10553)
  t289 = (v10600 - v10592)
  t290 = (v10562 | v10495)
  t291 = concat(extract<63:8>(v10495), ((v10632 == 1) ? 0x1 : 0x0))
  t292 = (v10655 ^ v10653)
  t293 = (v10668 * v10653)
  t294 = (v10679 >> 0x3c)
  t295 = (v10688 >> 0x20)
  t296 = (v10690 >> (zext<64>(extract<7:0>(v10681)) & 0x3f))
  t297 = concat(extract<63:8>(v10495), 0x0)
  t298 = (v10697 ^ v10675)
  t299 = (v10728 * v10653)
  t300 = (v10735 ^ v10482)
  t301 = concat(0x0, ((v10754 == 1) ? 0x1 : 0x0))
  t302 = (v10374 ^ v10771)
  t303 = (v10773 * v10771)
  t304 = (v10784 >> 0x3c)
  t305 = (v10793 >> 0x20)
  t306 = (v10795 >> (zext<64>(extract<7:0>(v10786)) & 0x3f))
  t307 = (v10802 ^ v10780)
  t308 = (v10809 * v10771)
  t309 = (v10816 ^ v10482)
  t310 = (v10820 - v9890)
  t311 = (v10859 + v10851)
  t312 = (v10592 + v8476)
  t313 = (v11007 * v10997)
  t314 = (v11024 - v11009)
  t315 = (v11055 - v11009)
  t316 = (v11087 + v11079)
  t317 = (v10997 - v11071)
  t318 = (v11154 - v11156)
  t319 = (v11175 * v11158)
  t320 = (v10912 - v11156)
  t321 = (v11181 - v11177)
  t322 = (v11197 + v11189)
  t323 = (v11177 + v11156)
  t324 = (v11158 - v11177)
  t325 = (v11290 - v11281)
  t326 = (v11300 + v10897)
  t327 = (v11302 + 0xec653)
  t328 = (v10897 + v11300)
  t329 = (v11344 & v11342)
  t330 = (v11353 & v11342)
  t331 = (v11369 >> 0x2a)
  t332 = zext<?>(v11380)
  t333 = zext<?>(v11396)
  t334 = (v11342 & v11292)
  t335 = zext<?>(v11420)
  t336 = (v11421 << 0x2a)
  t337 = (v11429 | v11405)
  t338 = (v11445 & v11443)
  t339 = (v11288 & v11443)
  t340 = (v11461 >> 0x24)
  t341 = zext<?>(v11479)
  t342 = zext<?>(v11495)
  t343 = (v11292 & v11443)
  t344 = zext<?>(v11519)
  t345 = (v11520 << 0x24)
  t346 = (v11528 | v11504)
  t347 = (v11542 - v11436)
  t348 = (v11558 - v11436)
  t349 = (v11554 + v11436)
  t350 = (v11560 - v11554)
  t351 = (v11609 * v11578)
  t352 = (v11616 + v11568)
  t353 = (v11628 | v10051)
  t354 = concat(extract<63:8>(v11480), 0x1)
  t355 = (v11630 | v10091)
  t356 = concat(extract<63:8>(v11692), ((v11662 == 0) ? 0x1 : 0x0))
  t357 = concat(extract<63:8>(v11692), (((v11662 == 0) ? 0x1 : 0x0) | 0x1))
  t358 = concat(extract<63:8>(v11692), ((((v11662 == 0) ? 0x1 : 0x0) | 0x1) & 0x73))
  t359 = zext<?>(v11733)
  t360 = (v11745 - v11747)
  t361 = (v11749 * v11736)
  t362 = (v11757 + v11747)
  t363 = (v11279 - v11544)
  t364 = (v11810 * v11817)
  t365 = (v11825 + v11544)
  t366 = (v11168 * v11852)
  t367 = (v11866 - v11860)
  t368 = (v11852 - v11860)
  t369 = (v11943 + v9840)
  t370 = (v12008 * v11593)
  t371 = (v12000 - v12016)
  t372 = (v12028 + v12020)
  t373 = (v12048 + v12042)
  t374 = (v12068 + v12070)
  t375 = (v12072 + 0xec653)
  t376 = (v12088 + v12016)
  t377 = (v12120 + v12112)
  t378 = (v12122 + v12080)
  t379 = (v12306 * v12304)
  t380 = (v12312 >> 0x20)
  t381 = (v12321 >> 0x3c)
  t382 = (v12314 >> (zext<64>(extract<7:0>(v12323)) & 0x3f))
  t383 = (v12330 ^ v12308)
  t384 = (v12339 * v12304)
  t385 = (v12346 ^ v12300)
  t386 = (v12302 << 0x30)
  t387 = (v12357 | v12196)
  t388 = (v12371 * v12350)
  t389 = -(v12373)
  t390 = (v12389 * v12350)
  t391 = (v12395 ^ v12300)
  t392 = (v12397 ^ v12391)
  t393 = (v12411 * v12350)
  t394 = (v12417 - v12413)
  t395 = extract<63:56>(v2048)
  t396 = extract<55:48>(v2048)
  t397 = extract<47:40>(v2048)
  t398 = extract<39:32>(v2048)
  t399 = extract<31:24>(v2048)
  t400 = extract<23:16>(v2048)
  t401 = extract<15:8>(v2048)
  t402 = extract<63:56>(v2050)
  t403 = extract<55:48>(v2050)
  t404 = extract<47:40>(v2050)
  t405 = extract<39:32>(v2050)
  t406 = extract<31:24>(v2050)
  t407 = extract<23:16>(v2050)
  t408 = extract<15:8>(v2050)
  t409 = extract<63:56>(v2054)
  t410 = extract<55:48>(v2054)
  t411 = extract<47:40>(v2054)
  t412 = extract<39:32>(v2054)
  t413 = extract<31:24>(v2054)
  t414 = extract<23:16>(v2054)
  t415 = extract<15:8>(v2054)
  t416 = extract<63:56>(v2058)
  t417 = extract<55:48>(v2058)
  t418 = extract<47:40>(v2058)
  t419 = extract<39:32>(v2058)
  t420 = extract<31:24>(v2058)
  t421 = extract<23:16>(v2058)
  t422 = extract<15:8>(v2058)
  t423 = extract<63:56>(v2056)
  t424 = extract<55:48>(v2056)
  t425 = extract<47:40>(v2056)
  t426 = extract<39:32>(v2056)
  t427 = extract<31:24>(v2056)
  t428 = extract<23:16>(v2056)
  t429 = extract<15:8>(v2056)
  t430 = extract<63:56>(v2051)
  t431 = extract<55:48>(v2051)
  t432 = extract<47:40>(v2051)
  t433 = extract<39:32>(v2051)
  t434 = extract<31:24>(v2051)
  t435 = extract<23:16>(v2051)
  t436 = extract<15:8>(v2051)
  t437 = extract<63:56>(v2053)
  t438 = extract<55:48>(v2053)
  t439 = extract<47:40>(v2053)
  t440 = extract<39:32>(v2053)
  t441 = extract<31:24>(v2053)
  t442 = extract<23:16>(v2053)
  t443 = extract<15:8>(v2053)
  t444 = extract<63:56>(v2055)
  t445 = extract<55:48>(v2055)
  t446 = extract<47:40>(v2055)
  t447 = extract<39:32>(v2055)
  t448 = extract<31:24>(v2055)
  t449 = extract<23:16>(v2055)
  t450 = extract<15:8>(v2055)
  t451 = extract<63:56>(v2057)
  t452 = extract<55:48>(v2057)
  t453 = extract<47:40>(v2057)
  t454 = extract<39:32>(v2057)
  t455 = extract<31:24>(v2057)
  t456 = extract<23:16>(v2057)
  t457 = extract<15:8>(v2057)
  t458 = extract<63:56>(v2403)
  t459 = extract<55:48>(v2403)
  t460 = extract<47:40>(v2403)
  t461 = extract<39:32>(v2403)
  t462 = extract<31:24>(v2403)
  t463 = extract<23:16>(v2403)
  t464 = extract<15:8>(v2403)
  t465 = extract<63:56>(v2059)
  t466 = extract<55:48>(v2059)
  t467 = extract<47:40>(v2059)
  t468 = extract<39:32>(v2059)
  t469 = extract<31:24>(v2059)
  t470 = extract<23:16>(v2059)
  t471 = extract<15:8>(v2059)
  t472 = extract<63:56>(v2049)
  t473 = extract<55:48>(v2049)
  t474 = extract<47:40>(v2049)
  t475 = extract<39:32>(v2049)
  t476 = extract<31:24>(v2049)
  t477 = extract<23:16>(v2049)
  t478 = extract<15:8>(v2049)
  t479 = extract<63:56>(v3740)
  t480 = extract<55:48>(v3740)
  t481 = extract<47:40>(v3740)
  t482 = extract<39:32>(v3740)
  t483 = extract<31:24>(v3740)
  t484 = extract<23:16>(v3740)
  t485 = extract<15:8>(v3740)
  t486 = (extract<31:0>(v3998) + zext<?>(v4139))
  t487 = extract<63:56>(v4194)
  t488 = extract<55:48>(v4194)
  t489 = extract<47:40>(v4194)
  t490 = extract<39:32>(v4194)
  t491 = extract<31:24>(v4194)
  t492 = extract<23:16>(v4194)
  t493 = extract<15:8>(v4194)
  t494 = extract<63:56>(v4698)
  t495 = extract<55:48>(v4698)
  t496 = extract<47:40>(v4698)
  t497 = extract<39:32>(v4698)
  t498 = extract<31:24>(v4698)
  t499 = extract<23:16>(v4698)
  t500 = extract<15:8>(v4698)
  t501 = extract<63:56>(v4713)
  t502 = extract<55:48>(v4713)
  t503 = extract<47:40>(v4713)
  t504 = extract<39:32>(v4713)
  t505 = extract<31:24>(v4713)
  t506 = extract<23:16>(v4713)
  t507 = extract<15:8>(v4713)
  t508 = extract<63:56>(v4726)
  t509 = extract<55:48>(v4726)
  t510 = extract<47:40>(v4726)
  t511 = extract<39:32>(v4726)
  t512 = extract<31:24>(v4726)
  t513 = extract<23:16>(v4726)
  t514 = extract<15:8>(v4726)
  t515 = extract<63:56>(v4739)
  t516 = extract<55:48>(v4739)
  t517 = extract<47:40>(v4739)
  t518 = extract<39:32>(v4739)
  t519 = extract<31:24>(v4739)
  t520 = extract<23:16>(v4739)
  t521 = extract<15:8>(v4739)
  t522 = extract<63:56>(v4752)
  t523 = extract<55:48>(v4752)
  t524 = extract<47:40>(v4752)
  t525 = extract<39:32>(v4752)
  t526 = extract<31:24>(v4752)
  t527 = extract<23:16>(v4752)
  t528 = extract<15:8>(v4752)
  t529 = extract<63:56>(v4765)
  t530 = extract<55:48>(v4765)
  t531 = extract<47:40>(v4765)
  t532 = extract<39:32>(v4765)
  t533 = extract<31:24>(v4765)
  t534 = extract<23:16>(v4765)
  t535 = extract<15:8>(v4765)
  t536 = extract<63:56>(v4778)
  t537 = extract<55:48>(v4778)
  t538 = extract<47:40>(v4778)
  t539 = extract<39:32>(v4778)
  t540 = extract<31:24>(v4778)
  t541 = extract<23:16>(v4778)
  t542 = extract<15:8>(v4778)
  t543 = extract<63:56>(v5710)
  t544 = extract<55:48>(v5710)
  t545 = extract<47:40>(v5710)
  t546 = extract<39:32>(v5710)
  t547 = extract<31:24>(v5710)
  t548 = extract<23:16>(v5710)
  t549 = extract<15:8>(v5710)
  t550 = extract<63:56>(v6505)
  t551 = extract<55:48>(v6505)
  t552 = extract<47:40>(v6505)
  t553 = extract<39:32>(v6505)
  t554 = extract<31:24>(v6505)
  t555 = extract<23:16>(v6505)
  t556 = extract<15:8>(v6505)
  t557 = extract<63:56>(v6641)
  t558 = extract<55:48>(v6641)
  t559 = extract<47:40>(v6641)
  t560 = extract<39:32>(v6641)
  t561 = extract<31:24>(v6641)
  t562 = extract<23:16>(v6641)
  t563 = extract<15:8>(v6641)
  t564 = extract<31:0>(v6664)
  t565 = (v6689 & 0x1fffff)
  t566 = (v6674 & 0x1fffff)
  t567 = extract<31:0>(v6726)
  t568 = (v6733 & 0x1fffff)
  t569 = -(v6700)
  t570 = extract<31:0>(v6787)
  t571 = -(extract<31:0>(v6787))
  t572 = (v6744 & 0x1fffff)
  t573 = (v6814 & 0x1fffff)
  t574 = extract<31:0>(v6855)
  t575 = (v6862 & 0x1fffff)
  t576 = extract<31:24>(v6865)
  t577 = extract<23:16>(v6865)
  t578 = extract<15:8>(v6865)
  t579 = (v6847 - v6839)
  t580 = (v6747 + v6996)
  t581 = -(v6999)
  t582 = (v7008 & 0x1fffff)
  t583 = extract<31:0>(v7031)
  t584 = (v7042 & v6996)
  t585 = (v7045 | extract<31:0>(v6977))
  t586 = (v6887 & 0x1fffff)
  t587 = -(v7053)
  t588 = (0x1fffff & v7087)
  t589 = extract<31:0>(v7129)
  t590 = (v7096 - v7071)
  t591 = extract<63:56>(v7247)
  t592 = extract<55:48>(v7247)
  t593 = extract<47:40>(v7247)
  t594 = extract<39:32>(v7247)
  t595 = extract<31:24>(v7247)
  t596 = extract<23:16>(v7247)
  t597 = extract<15:8>(v7247)
  t598 = extract<63:56>(v7260)
  t599 = extract<55:48>(v7260)
  t600 = extract<47:40>(v7260)
  t601 = extract<39:32>(v7260)
  t602 = extract<31:24>(v7260)
  t603 = extract<23:16>(v7260)
  t604 = extract<15:8>(v7260)
  t605 = (v7053 + v6890)
  t606 = -(v7289)
  t607 = (v7298 & 0x1fffff)
  t608 = (((((v7312 == 1) ? 0x1 : 0x0) & ((((~(v6971) & ~(v6975)) == 1) ? 0x1 : 0x0) | (((v7029 == 1) ? 0x1 : 0x0) & v6793))) | (((~(v7226) & ~(v7230)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7146) ^ extract<7:0>(v7129)))
  t609 = zext<?>(v7337)
  t610 = extract<63:56>(v7535)
  t611 = extract<55:48>(v7535)
  t612 = extract<47:40>(v7535)
  t613 = extract<39:32>(v7535)
  t614 = extract<31:24>(v7535)
  t615 = extract<23:16>(v7535)
  t616 = extract<15:8>(v7535)
  t617 = extract<63:56>(v7613)
  t618 = extract<55:48>(v7613)
  t619 = extract<47:40>(v7613)
  t620 = extract<39:32>(v7613)
  t621 = extract<31:24>(v7613)
  t622 = extract<23:16>(v7613)
  t623 = extract<15:8>(v7613)
  t624 = extract<63:56>(v7655)
  t625 = extract<55:48>(v7655)
  t626 = extract<47:40>(v7655)
  t627 = extract<39:32>(v7655)
  t628 = extract<31:24>(v7655)
  t629 = extract<23:16>(v7655)
  t630 = extract<15:8>(v7655)
  t631 = extract<63:56>(v7762)
  t632 = extract<55:48>(v7762)
  t633 = extract<47:40>(v7762)
  t634 = extract<39:32>(v7762)
  t635 = extract<31:24>(v7762)
  t636 = extract<23:16>(v7762)
  t637 = extract<15:8>(v7762)
  t638 = extract<63:56>(v7860)
  t639 = extract<55:48>(v7860)
  t640 = extract<47:40>(v7860)
  t641 = extract<39:32>(v7860)
  t642 = extract<31:24>(v7860)
  t643 = extract<23:16>(v7860)
  t644 = extract<15:8>(v7860)
  t645 = extract<63:56>(v8003)
  t646 = extract<55:48>(v8003)
  t647 = extract<47:40>(v8003)
  t648 = extract<39:32>(v8003)
  t649 = extract<31:24>(v8003)
  t650 = extract<23:16>(v8003)
  t651 = extract<15:8>(v8003)
  t652 = extract<63:56>(v8489)
  t653 = extract<55:48>(v8489)
  t654 = extract<47:40>(v8489)
  t655 = extract<39:32>(v8489)
  t656 = extract<31:24>(v8489)
  t657 = extract<23:16>(v8489)
  t658 = extract<15:8>(v8489)
  t659 = extract<63:56>(v8502)
  t660 = extract<55:48>(v8502)
  t661 = extract<47:40>(v8502)
  t662 = extract<39:32>(v8502)
  t663 = extract<31:24>(v8502)
  t664 = extract<23:16>(v8502)
  t665 = extract<15:8>(v8502)
  t666 = extract<63:56>(v8515)
  t667 = extract<55:48>(v8515)
  t668 = extract<47:40>(v8515)
  t669 = extract<39:32>(v8515)
  t670 = extract<31:24>(v8515)
  t671 = extract<23:16>(v8515)
  t672 = extract<15:8>(v8515)
  t673 = extract<63:56>(v8528)
  t674 = extract<55:48>(v8528)
  t675 = extract<47:40>(v8528)
  t676 = extract<39:32>(v8528)
  t677 = extract<31:24>(v8528)
  t678 = extract<23:16>(v8528)
  t679 = extract<15:8>(v8528)
  t680 = extract<63:56>(v8543)
  t681 = extract<55:48>(v8543)
  t682 = extract<47:40>(v8543)
  t683 = extract<39:32>(v8543)
  t684 = extract<31:24>(v8543)
  t685 = extract<23:16>(v8543)
  t686 = extract<15:8>(v8543)
  t687 = extract<63:56>(v8556)
  t688 = extract<55:48>(v8556)
  t689 = extract<47:40>(v8556)
  t690 = extract<39:32>(v8556)
  t691 = extract<31:24>(v8556)
  t692 = extract<23:16>(v8556)
  t693 = extract<15:8>(v8556)
  t694 = extract<63:56>(v8569)
  t695 = extract<55:48>(v8569)
  t696 = extract<47:40>(v8569)
  t697 = extract<39:32>(v8569)
  t698 = extract<31:24>(v8569)
  t699 = extract<23:16>(v8569)
  t700 = extract<15:8>(v8569)
  t701 = (extract<31:0>(v8716) * 0x181)
  t702 = (v8734 + extract<95:64>((zext<?>(v8725) * 0x8973b94000000000)))
  t703 = ((extract<95:64>((zext<?>(v8756) * 0x4ce0d5460625cee5)) + v8739) + zext<?>(v8772))
  t704 = (v8778 << 0x1a)
  t705 = (v8827 | extract<31:0>(v8820))
  t706 = (extract<31:0>(v8859) & 0x1a39f73)
  t707 = (v8852 - v8845)
  t708 = (v8835 + zext<?>(v8876))
  t709 = (v8852 - v8891)
  t710 = (v8882 - (v8866 + zext<?>(v8900)))
  t711 = (v8906 + 0x2d1cfb9)
  t712 = extract<63:56>(v8931)
  t713 = extract<55:48>(v8931)
  t714 = extract<47:40>(v8931)
  t715 = extract<39:32>(v8931)
  t716 = extract<31:24>(v8931)
  t717 = extract<23:16>(v8931)
  t718 = extract<15:8>(v8931)
  t719 = (v9738 - v9745)
  t720 = (0x1 & ((v9676 == 1) ? 0x1 : 0x0))
  t721 = zext<?>(v9766)
  t722 = (extract<31:0>(v9764) & v9767)
  t723 = extract<63:56>(v9811)
  t724 = extract<55:48>(v9811)
  t725 = extract<47:40>(v9811)
  t726 = extract<39:32>(v9811)
  t727 = extract<31:24>(v9810)
  t728 = extract<23:16>(v9810)
  t729 = extract<15:8>(v9810)
  t730 = extract<63:56>(v9840)
  t731 = extract<55:48>(v9840)
  t732 = extract<47:40>(v9840)
  t733 = extract<39:32>(v9840)
  t734 = extract<31:24>(v9840)
  t735 = extract<23:16>(v9840)
  t736 = extract<15:8>(v9840)
  t737 = extract<63:56>(v10051)
  t738 = extract<55:48>(v10051)
  t739 = extract<47:40>(v10051)
  t740 = extract<39:32>(v10051)
  t741 = extract<31:24>(v10051)
  t742 = extract<23:16>(v10051)
  t743 = extract<15:8>(v10051)
  t744 = extract<63:56>(v10091)
  t745 = extract<55:48>(v10091)
  t746 = extract<47:40>(v10091)
  t747 = extract<39:32>(v10091)
  t748 = extract<31:24>(v10091)
  t749 = extract<23:16>(v10091)
  t750 = extract<15:8>(v10091)
  t751 = extract<63:56>(v10245)
  t752 = extract<55:48>(v10245)
  t753 = extract<47:40>(v10245)
  t754 = extract<39:32>(v10245)
  t755 = extract<31:24>(v10245)
  t756 = extract<23:16>(v10245)
  t757 = extract<15:8>(v10245)
  t758 = extract<63:56>(v9413)
  t759 = extract<55:48>(v9413)
  t760 = extract<47:40>(v9413)
  t761 = extract<39:32>(v9413)
  t762 = extract<31:24>(v9413)
  t763 = extract<23:16>(v9413)
  t764 = extract<15:8>(v9413)
  t765 = (v10739 - v10746)
  t766 = extract<63:56>(v11135)
  t767 = extract<55:48>(v11135)
  t768 = extract<47:40>(v11135)
  t769 = extract<39:32>(v11135)
  t770 = extract<31:24>(v11135)
  t771 = extract<23:16>(v11135)
  t772 = extract<15:8>(v11135)
  t773 = extract<63:56>(v11256)
  t774 = extract<55:48>(v11256)
  t775 = extract<47:40>(v11256)
  t776 = extract<39:32>(v11256)
  t777 = extract<31:24>(v11256)
  t778 = extract<23:16>(v11256)
  t779 = extract<15:8>(v11256)
  t780 = extract<63:56>(v11304)
  t781 = extract<55:48>(v11304)
  t782 = extract<47:40>(v11304)
  t783 = extract<39:32>(v11304)
  t784 = extract<31:24>(v11304)
  t785 = extract<23:16>(v11304)
  t786 = extract<15:8>(v11304)
  t787 = extract<63:56>(v11323)
  t788 = extract<55:48>(v11323)
  t789 = extract<47:40>(v11323)
  t790 = extract<39:32>(v11323)
  t791 = extract<31:24>(v11323)
  t792 = extract<23:16>(v11323)
  t793 = extract<15:8>(v11323)
  t794 = extract<31:0>(v11371)
  t795 = (v11355 - v11346)
  t796 = (extract<31:0>(v11371) + zext<?>(v11390))
  t797 = (v11355 - v11405)
  t798 = (v11396 - (v11380 + zext<?>(v11414)))
  t799 = extract<31:0>(v11463)
  t800 = (v11454 - v11504)
  t801 = (v11495 - (v11479 + zext<?>(v11513)))
  t802 = extract<63:56>(v11666)
  t803 = extract<55:48>(v11666)
  t804 = extract<47:40>(v11666)
  t805 = extract<39:32>(v11666)
  t806 = extract<31:24>(v11666)
  t807 = extract<23:16>(v11666)
  t808 = extract<15:8>(v11666)
  t809 = extract<63:56>(v11679)
  t810 = extract<55:48>(v11679)
  t811 = extract<47:40>(v11679)
  t812 = extract<39:32>(v11679)
  t813 = extract<31:24>(v11679)
  t814 = extract<23:16>(v11679)
  t815 = extract<15:8>(v11679)
  t816 = extract<63:56>(v11692)
  t817 = extract<55:48>(v11692)
  t818 = extract<47:40>(v11692)
  t819 = extract<39:32>(v11692)
  t820 = extract<31:24>(v11692)
  t821 = extract<23:16>(v11692)
  t822 = extract<15:8>(v11692)
  t823 = extract<63:56>(v11620)
  t824 = extract<55:48>(v11620)
  t825 = extract<47:40>(v11620)
  t826 = extract<39:32>(v11620)
  t827 = extract<31:24>(v11620)
  t828 = extract<23:16>(v11620)
  t829 = extract<15:8>(v11620)
  t830 = ((((v11662 == 0) ? 0x1 : 0x0) | 0x1) & 0x73)
  t831 = zext<?>(v11732)
  t832 = extract<63:56>(v11761)
  t833 = extract<55:48>(v11761)
  t834 = extract<47:40>(v11761)
  t835 = extract<39:32>(v11761)
  t836 = extract<31:24>(v11761)
  t837 = extract<23:16>(v11761)
  t838 = extract<15:8>(v11761)
  t839 = extract<63:56>(v11829)
  t840 = extract<55:48>(v11829)
  t841 = extract<47:40>(v11829)
  t842 = extract<39:32>(v11829)
  t843 = extract<31:24>(v11829)
  t844 = extract<23:16>(v11829)
  t845 = extract<15:8>(v11829)
  t846 = extract<63:56>(v11922)
  t847 = extract<55:48>(v11922)
  t848 = extract<47:40>(v11922)
  t849 = extract<39:32>(v11922)
  t850 = extract<31:24>(v11922)
  t851 = extract<23:16>(v11922)
  t852 = extract<15:8>(v11922)
  t853 = extract<63:56>(v11951)
  t854 = extract<55:48>(v11951)
  t855 = extract<47:40>(v11951)
  t856 = extract<39:32>(v11951)
  t857 = extract<31:24>(v11951)
  t858 = extract<23:16>(v11951)
  t859 = extract<15:8>(v11951)
  t860 = extract<63:56>(v12178)
  t861 = extract<55:48>(v12178)
  t862 = extract<47:40>(v12178)
  t863 = extract<39:32>(v12178)
  t864 = extract<31:24>(v12178)
  t865 = extract<23:16>(v12178)
  t866 = extract<15:8>(v12178)
  t867 = extract<63:56>(v12186)
  t868 = extract<55:48>(v12186)
  t869 = extract<47:40>(v12186)
  t870 = extract<39:32>(v12186)
  t871 = extract<31:24>(v12186)
  t872 = extract<23:16>(v12186)
  t873 = extract<15:8>(v12186)
  t874 = extract<63:56>(v12218)
  t875 = extract<55:48>(v12218)
  t876 = extract<47:40>(v12218)
  t877 = extract<39:32>(v12218)
  t878 = extract<31:24>(v12218)
  t879 = extract<23:16>(v12218)
  t880 = extract<15:8>(v12218)
  t881 = extract<63:56>(v12216)
  t882 = extract<55:48>(v12216)
  t883 = extract<47:40>(v12216)
  t884 = extract<39:32>(v12216)
  t885 = extract<31:24>(v12216)
  t886 = extract<23:16>(v12216)
  t887 = extract<15:8>(v12216)
  t888 = extract<7:0>(v12364)
  t889 = (0x2 * extract<7:0>(v12364))
  t890 = (0x3 * extract<7:0>(v12364))
  t891 = (0x4 * extract<7:0>(v12364))
  t892 = (0x5 * extract<7:0>(v12364))
  t893 = (0x6 * extract<7:0>(v12364))
  t894 = (0x7 * extract<7:0>(v12364))
  t895 = (0x8 * extract<7:0>(v12364))
  t896 = (0x9 * extract<7:0>(v12364))
  t897 = (0xa * extract<7:0>(v12364))
  t898 = (0xb * extract<7:0>(v12364))
  t899 = (0xc * extract<7:0>(v12364))
  t900 = (0xd * extract<7:0>(v12364))
  t901 = (0xe * extract<7:0>(v12364))
  t902 = (0xf * extract<7:0>(v12364))
  t903 = (0x10 * extract<7:0>(v12364))
  t904 = (0x11 * extract<7:0>(v12364))
  t905 = (0x12 * extract<7:0>(v12364))
  t906 = (0x13 * extract<7:0>(v12364))
  t907 = (0x14 * extract<7:0>(v12364))
  t908 = (0x15 * extract<7:0>(v12364))
  t909 = (0x16 * extract<7:0>(v12364))
  t910 = (0x17 * extract<7:0>(v12364))
  t911 = (0x18 * extract<7:0>(v12364))
  t912 = (0x19 * extract<7:0>(v12364))
  t913 = (0x1a * extract<7:0>(v12364))
  t914 = (0x1b * extract<7:0>(v12364))
  t915 = (0x1c * extract<7:0>(v12364))
  t916 = (0x1d * extract<7:0>(v12364))
  t917 = (0x1e * extract<7:0>(v12364))
  t918 = (0x1f * extract<7:0>(v12364))
  t919 = (0x20 * extract<7:0>(v12364))
  t920 = (0x21 * extract<7:0>(v12364))
  t921 = (0x22 * extract<7:0>(v12364))
  t922 = (0x23 * extract<7:0>(v12364))
  t923 = (0x24 * extract<7:0>(v12364))
  t924 = (0x25 * extract<7:0>(v12364))
  t925 = (0x26 * extract<7:0>(v12364))
  t926 = (0x27 * extract<7:0>(v12364))
  t927 = (0x28 * extract<7:0>(v12364))
  t928 = (0x29 * extract<7:0>(v12364))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420a8b41: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141755694: mov rbp, rsp
    rbp = v2783;

    // 0x14175569e: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1417556a6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1417556b2: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1417556e8: mov rsi, rax
    rsi = v2843;

    // 0x1417556eb: mov r9, rax
    r9 = v2843;

    // 0x1417556ee: xor rsi, rdx
    rsi = v2845;

    // 0x1417556f5: mov rcx, rsi
    rcx = v2858;

    // 0x1417556fc: mov rax, rsi
    rax = v2858;

    // 0x14175571a: mov rsi, r9
    rsi = v2849;

    // 0x14175571d: mov r15, r9
    r15 = v2849;

    // 0x141755720: xor rsi, rdx
    rsi = v2906;

    // 0x141755727: mov rcx, rsi
    rcx = v2919;

    // 0x14175572e: mov r9, rsi
    r9 = v2919;

    // 0x141755742: mov r14, r9
    r14 = v2955;

    // 0x14175575c: mov rdx, r15
    rdx = v2910;

    // 0x141755763: xor rdx, rax
    rdx = v2977;

    // 0x14175576a: mov rcx, rdx
    rcx = v2999;

    // 0x141755771: mov r9, rdx
    r9 = v2999;

    // 0x141755798: or rax, rsi
    rax = v2970;

    // 0x1417557a8: mov rsi, r15
    rsi = v2910;

    // 0x1417557ab: xor rsi, rax
    rsi = v3082;

    // 0x1417557b2: mov rcx, rsi
    rcx = v3093;

    // 0x1417557b9: mov r9, rsi
    r9 = v3093;

    // 0x1417557e8: imul rax, rcx
    rax = v3150;

    // 0x1417557ec: mov r15, rcx
    r15 = v3156;

    // 0x14175581a: mov rsi, rdx
    rsi = v3216;

    // 0x141755855: mov rcx, r11
    rcx = v3280;

    // 0x14175586e: mov rax, rdx
    rax = v3267;

    // 0x141755871: or rax, rsi
    rax = v3218;

    // 0x141755874: mov r14, rsi
    r14 = v3218;

    // 0x14175587f: add r13, rdi
    r13 = v3327;

    // 0x1417558aa: imul r8, r15
    r8 = v3399;

    // 0x1417558bb: add rsi, rdx
    rsi = v3450;

    // 0x1417558d3: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14175590c: imul rsi, r15
    rsi = v3527;

    // 0x141755913: imul rcx, r9
    rcx = v3565;

    // 0x14175593e: add r11, rsi
    r11 = v3612;

    // 0x141755972: sub rdx, rsi
    rdx = v3690;

    // 0x14175598b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2807;

    // 0x14175598f: mov r8, rdx
    r8 = v3729;

    // 0x141755995: mov r15, qword ptr [r12 + 0xf8]
    r15 = v2053;

    // 0x14175599d: mov rdi, r15
    rdi = v3740;

    // 0x1417559a4: and rdi, rcx
    rdi = t1;

    // 0x1417559a7: mov r11, rdx
    r11 = v3729;

    // 0x1417559b1: shr r15, 0x1e
    r15 = t2;

    // 0x1417559b5: and r15, rcx
    r15 = t3;

    // 0x1417559b8: mov rcx, rdx
    rcx = v3729;

    // 0x1417559c2: mov r13, rdi
    r13 = v3755;

    // 0x1417559cd: mov rsi, r13
    rsi = v3811;

    // 0x1417559d4: add rsi, rdi
    rsi = v3807;

    // 0x1417559d7: mov r10, r15
    r10 = v3785;

    // 0x1417559de: mov r9, r12
    r9 = v2673;

    // 0x1417559e8: mov r12, r10
    r12 = v3834;

    // 0x1417559ef: add r12, rsi
    r12 = v3824;

    // 0x141755a02: mov r9, qword ptr [r9 + 0x120]
    r9 = v2057;

    // 0x141755a09: mov rax, r12
    rax = v3860;

    // 0x141755a0c: lea rdx, [r12 + r9]
    rdx = v3884;

    // 0x141755a13: add r12, r12
    r12 = v3890;

    // 0x141755a16: mov r14, rdx
    r14 = v3888;

    // 0x141755a19: sub rdx, r12
    rdx = v3888;

    // 0x141755a20: mov r11, qword ptr [rbp - 8]
    r11 = v3740;

    // 0x141755a24: shr r11, 0x3c
    r11 = t4;

    // 0x141755a30: mov r8, qword ptr [rbp - 0x30]
    r8 = v3708;

    // 0x141755a5c: and r14, r8
    r14 = t5;

    // 0x141755a5f: mov r11, r9
    r11 = v3884;

    // 0x141755a62: shr r11, 0x24
    r11 = t6;

    // 0x141755a66: mov r8, rbx
    r8 = v3877;

    // 0x141755a9a: shr r9, 0x23
    r9 = t7;

    // 0x141755aa8: adc r8d, r11d
    r8 = t8;

    // 0x141755aab: add r8d, ecx
    r8 = t8;

    // 0x141755ab8: and rdx, rcx
    rdx = t9;

    // 0x141755abe: sbb r8d, ebx
    r8 = t8;

    // 0x141755ac1: shl r8, 0x24
    r8 = t10;

    // 0x141755ac5: or r8, rdx
    r8 = t11;

    // 0x141755acf: mov rax, qword ptr [rbp - 0xb8]
    rax = v2805;

    // 0x141755ad9: sub r8, rax
    r8 = t12;

    // 0x141755ae6: add rdx, r8
    rdx = t13;

    // 0x141755af3: mov r15, qword ptr [rbp - 0x80]
    r15 = v2820;

    // 0x141755b02: sub rcx, rdx
    rcx = v4251;

    // 0x141755b12: add rdx, rax
    rdx = v4214;

    // 0x141755b27: add rax, rsi
    rax = v4291;

    // 0x141755b31: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x141755b38: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141755b4a: mov rsi, rax
    rsi = v4324;

    // 0x141755b4d: mov r11, rax
    r11 = v4324;

    // 0x141755b57: mov rcx, rsi
    rcx = v4339;

    // 0x141755b5e: mov rax, rsi
    rax = v4339;

    // 0x141755b72: mov r9, r11
    r9 = v4330;

    // 0x141755b7c: mov rcx, r9
    rcx = v4379;

    // 0x141755b83: mov r8, r9
    r8 = v4379;

    // 0x141755bb5: mov rdx, r11
    rdx = v4330;

    // 0x141755bbf: mov rcx, rdx
    rcx = v4458;

    // 0x141755bc6: mov rsi, rdx
    rsi = v4458;

    // 0x141755bf1: mov rsi, r11
    rsi = v4330;

    // 0x141755c02: mov rcx, rsi
    rcx = v4536;

    // 0x141755c09: mov rdi, rsi
    rdi = v4536;

    // 0x141755c10: shr rdi, cl
    rdi = v4551;

    // 0x141755c3c: mov rsi, r11
    rsi = v4330;

    // 0x141755c46: mov rcx, rsi
    rcx = v4619;

    // 0x141755c4d: mov rdi, rsi
    rdi = v4619;

    // 0x141755c70: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141755c78: mov r13, qword ptr [r12 + 8]
    r13 = v2048;

    // 0x141755c7d: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141755c86: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141755c8b: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141755c9a: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141755ca9: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141755cb8: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141755cc7: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141755cd3: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141755cec: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3361;

    // 0x141755d05: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3458;

    // 0x141755d20: mov rsi, rcx
    rsi = v4812;

    // 0x141755d23: mov rdi, rcx
    rdi = v4812;

    // 0x141755d26: xor rsi, rax
    rsi = v4827;

    // 0x141755d2d: mov rcx, rsi
    rcx = v4840;

    // 0x141755d34: mov rdx, rsi
    rdx = v4840;

    // 0x141755d4b: mov r9, rdi
    r9 = v4831;

    // 0x141755d4e: mov r10, rdi
    r10 = v4831;

    // 0x141755d51: xor r9, rsi
    r9 = v4876;

    // 0x141755d58: mov rcx, r9
    rcx = v4889;

    // 0x141755d5f: mov rdi, r9
    rdi = v4889;

    // 0x141755d97: mov rsi, r10
    rsi = v4880;

    // 0x141755d9e: xor rsi, rdx
    rsi = v4969;

    // 0x141755da5: mov rcx, rsi
    rcx = v4991;

    // 0x141755dac: mov r9, rsi
    r9 = v4991;

    // 0x141755dcd: mov r8, rcx
    r8 = v5040;

    // 0x141755dde: mov rsi, r10
    rsi = v4880;

    // 0x141755de1: xor rsi, rdx
    rsi = v5060;

    // 0x141755de8: mov rcx, rsi
    rcx = v5071;

    // 0x141755def: mov r9, rsi
    r9 = v5071;

    // 0x141755e1f: mov r10, qword ptr [rbp - 0x70]
    r10 = v3237;

    // 0x141755e26: mov rdi, rcx
    rdi = v5163;

    // 0x141755e3a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2910;

    // 0x141755e3e: xor rsi, rax
    rsi = v5183;

    // 0x141755e45: mov rcx, rsi
    rcx = v5194;

    // 0x141755e4c: mov rdx, rsi
    rdx = v5194;

    // 0x141755e4f: mov r9, rsi
    r9 = v5194;

    // 0x141755e59: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3167;

    // 0x141755e7d: sub rcx, rbx
    rcx = v5274;

    // 0x141755e80: imul rcx, rdi
    rcx = v5276;

    // 0x141755e84: add rcx, rbx
    rcx = v5284;

    // 0x141755e97: imul r14, rsi
    r14 = v5306;

    // 0x141755ea8: mov rdi, r11
    rdi = v4711;

    // 0x141755eab: xor rdi, rsi
    rdi = t14;

    // 0x141755eae: imul rdi, rsi
    rdi = t15;

    // 0x141755eb2: mov rcx, rdi
    rcx = v5337;

    // 0x141755eb5: shr rcx, 0x3c
    rcx = t16;

    // 0x141755eb9: mov rdx, rdi
    rdx = v5337;

    // 0x141755ebc: shr rdx, 0x20
    rdx = t17;

    // 0x141755ec0: shr rdx, cl
    rdx = t18;

    // 0x141755ec3: xor rdx, rdi
    rdx = t19;

    // 0x141755ed0: mov r10, r11
    r10 = v4711;

    // 0x141755ed3: xor r10, r9
    r10 = t20;

    // 0x141755ed6: imul r10, r9
    r10 = t21;

    // 0x141755eda: mov rcx, r10
    rcx = v5384;

    // 0x141755edd: shr rcx, 0x3c
    rcx = t22;

    // 0x141755ee1: mov rdi, r10
    rdi = v5384;

    // 0x141755ee4: shr rdi, 0x20
    rdi = t23;

    // 0x141755ee8: shr rdi, cl
    rdi = t24;

    // 0x141755eeb: imul rdx, rsi
    rdx = t25;

    // 0x141755eef: xor rdi, r10
    rdi = t26;

    // 0x141755ef2: imul rdi, r9
    rdi = t27;

    // 0x141755ef6: xor rdi, rdx
    rdi = t28;

    // 0x141755f03: mov r9, r11
    r9 = v4711;

    // 0x141755f06: xor r9, rsi
    r9 = t29;

    // 0x141755f09: imul r9, rsi
    r9 = t30;

    // 0x141755f0d: mov rcx, r9
    rcx = v5446;

    // 0x141755f10: shr rcx, 0x3c
    rcx = t31;

    // 0x141755f14: mov r10, r9
    r10 = v5446;

    // 0x141755f17: shr r10, 0x20
    r10 = t32;

    // 0x141755f1b: shr r10, cl
    r10 = t33;

    // 0x141755f28: xor rcx, rdi
    rcx = t34;

    // 0x141755f2b: xor r10, r9
    r10 = t35;

    // 0x141755f2e: imul r10, rsi
    r10 = t36;

    // 0x141755f32: xor r10, rdx
    r10 = t37;

    // 0x141755f3f: xor rsi, r10
    rsi = t38;

    // 0x141755f42: or rsi, rcx
    rsi = t39;

    // 0x141755f4f: mov r9, r11
    r9 = v4711;

    // 0x141755f52: xor r9, rdi
    r9 = t40;

    // 0x141755f55: imul r9, rdi
    r9 = t41;

    // 0x141755f59: mov rcx, r9
    rcx = v5529;

    // 0x141755f5c: shr rcx, 0x3c
    rcx = t42;

    // 0x141755f60: mov r10, r9
    r10 = v5529;

    // 0x141755f63: shr r10, 0x20
    r10 = t43;

    // 0x141755f67: shr r10, cl
    r10 = t44;

    // 0x141755f6a: xor r10, r9
    r10 = t45;

    // 0x141755f6d: imul r10, rdi
    r10 = t46;

    // 0x141755f71: xor r10, rdx
    r10 = t47;

    // 0x141755f7e: xor rcx, r10
    rcx = t48;

    // 0x141755f84: mov r12, r15
    r12 = v4242;

    // 0x141755f87: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3218;

    // 0x141755fa5: or rcx, rsi
    rcx = t49;

    // 0x141755fa8: sete r10b
    r10 = t50;

    // 0x141755fac: mov rbx, r10
    rbx = v5637;

    // 0x141755fb9: xor r11, rsi
    r11 = t51;

    // 0x141755fbc: imul r11, rsi
    r11 = t52;

    // 0x141755fc0: mov rcx, r11
    rcx = v5650;

    // 0x141755fc3: shr rcx, 0x3c
    rcx = t53;

    // 0x141755fc7: mov r10, r11
    r10 = v5650;

    // 0x141755fca: shr r10, 0x20
    r10 = t54;

    // 0x141755fce: shr r10, cl
    r10 = t55;

    // 0x141755fd3: mov r8, rbx
    r8 = v5679;

    // 0x141755fda: xor r10, r11
    r10 = t56;

    // 0x141755fdd: imul r10, rsi
    r10 = t57;

    // 0x141755fe1: xor r10, rdx
    r10 = t58;

    // 0x141755fe8: mov rsi, r10
    rsi = v5710;

    // 0x141755feb: sub rsi, r14
    rsi = t59;

    // 0x141755fee: sub rsi, r9
    rsi = v5730;

    // 0x141755ffb: mov rax, qword ptr [rbp - 0x58]
    rax = v2807;

    // 0x141755fff: mov r10, rax
    r10 = v5748;

    // 0x141756002: xor r10, rdi
    r10 = v5746;

    // 0x141756009: mov rcx, r10
    rcx = v5759;

    // 0x141756010: mov r15, r10
    r15 = v5759;

    // 0x141756024: add rdx, rsi
    rdx = t60;

    // 0x141756038: mov rdi, rax
    rdi = v5748;

    // 0x14175603b: xor rdi, rsi
    rdi = v5809;

    // 0x141756042: mov rcx, rdi
    rcx = v5820;

    // 0x141756049: mov r10, rdi
    r10 = v5820;

    // 0x141756074: mov r11, rax
    r11 = v5748;

    // 0x141756077: xor r11, r10
    r11 = v5876;

    // 0x14175607e: mov rcx, r11
    rcx = v5887;

    // 0x141756085: mov rdi, r11
    rdi = v5887;

    // 0x1417560a3: mov r11, rax
    r11 = v5748;

    // 0x1417560a6: xor r11, r10
    r11 = v5934;

    // 0x1417560ad: mov rcx, r11
    rcx = v5945;

    // 0x1417560b4: mov rbx, r11
    rbx = v5945;

    // 0x1417560e9: mov r10, qword ptr [rbp - 0x10]
    r10 = v3660;

    // 0x1417560f0: mov r11, r12
    r11 = v5587;

    // 0x1417560fa: add r12, r14
    r12 = v5318;

    // 0x14175612b: mov r10, rax
    r10 = v5748;

    // 0x14175612e: xor r10, rdi
    r10 = v6078;

    // 0x141756135: mov rcx, r10
    rcx = v6089;

    // 0x14175613c: mov rax, r10
    rax = v6089;

    // 0x141756157: mov rcx, rax
    rcx = v6129;

    // 0x14175615d: sub rcx, r9
    rcx = v6149;

    // 0x141756160: sub rcx, rdx
    rcx = v6157;

    // 0x141756163: sub rcx, rsi
    rcx = v6165;

    // 0x141756177: add r12, rsi
    r12 = v6191;

    // 0x14175617e: mov r15, r8
    r15 = v6071;

    // 0x14175618e: add r12, rax
    r12 = v6215;

    // 0x141756195: mov rsi, r11
    rsi = v6025;

    // 0x1417561a0: mov r11, qword ptr [rbp - 0x98]
    r11 = v4795;

    // 0x1417561a7: mov rax, r11
    rax = v6261;

    // 0x1417561ad: sub r13, rax
    r13 = v4696;

    // 0x1417561b2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5120;

    // 0x1417561bd: mov r12, qword ptr [rbp - 0x20]
    r12 = v4956;

    // 0x1417561c4: mov r9, qword ptr [rbp - 0x50]
    r9 = v5227;

    // 0x1417561c8: mov rcx, r9
    rcx = v6307;

    // 0x1417561cb: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3267;

    // 0x1417561d2: or rcx, rdi
    rcx = v6309;

    // 0x1417561d5: or rcx, r12
    rcx = v6313;

    // 0x1417561dc: imul rcx, r13
    rcx = v6272;

    // 0x1417561e0: add rax, rcx
    rax = v6338;

    // 0x1417561e3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4713;

    // 0x1417561ea: sub rdx, rax
    rdx = t61;

    // 0x1417561ed: mov r8, qword ptr [rbp - 0x40]
    r8 = v5591;

    // 0x1417561f5: add rcx, rdx
    rcx = v6338;

    // 0x1417561f8: mov r10, rdx
    r10 = v6362;

    // 0x1417561fb: sub r13, rcx
    r13 = t62;

    // 0x1417561fe: mov rcx, r13
    rcx = v6376;

    // 0x141756201: mov r14, qword ptr [rbp - 0x18]
    r14 = v5679;

    // 0x141756216: sub rdx, rax
    rdx = t63;

    // 0x141756219: sub rdx, r10
    rdx = v6401;

    // 0x14175621c: sub rdx, rcx
    rdx = v6409;

    // 0x141756229: add rsi, rdx
    rsi = t64;

    // 0x14175622c: add r10, rax
    r10 = v6342;

    // 0x14175622f: sub r13, rcx
    r13 = v6376;

    // 0x141756232: add r10, rcx
    r10 = v6435;

    // 0x141756240: sub r13, rsi
    r13 = v6443;

    // 0x141756243: add r10, rsi
    r10 = v6451;

    // 0x141756251: add r10, r13
    r10 = v6482;

    // 0x14175625b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4765;

    // 0x14175625f: mov r13, qword ptr [rbp - 0x28]
    r13 = v4698;

    // 0x141756263: sub r13, rdx
    r13 = t65;

    // 0x141756266: mov rax, r8
    rax = v6360;

    // 0x141756269: or rax, rdi
    rax = v6311;

    // 0x14175626c: or rax, r14
    rax = v6386;

    // 0x14175626f: or rax, r9
    rax = v6307;

    // 0x141756272: or rax, r12
    rax = v6552;

    // 0x141756279: imul rax, r13
    rax = v6528;

    // 0x14175627d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2807;

    // 0x141756281: sub rcx, rdx
    rcx = t66;

    // 0x141756284: add rdx, rax
    rdx = t67;

    // 0x141756287: sub rcx, rax
    rcx = t68;

    // 0x14175628a: sub r13, rax
    r13 = t69;

    // 0x141756291: add rdx, rcx
    rdx = v6591;

    // 0x141756294: mov rax, r13
    rax = v6607;

    // 0x141756297: sub rax, rcx
    rax = v6627;

    // 0x14175629e: add rax, rdx
    rax = v6619;

    // 0x1417562a5: mov r14, r11
    r14 = v6261;

    // 0x1417562ab: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4752;

    // 0x1417562b2: or eax, r15d
    rax = t70;

    // 0x1417562b5: lea r13d, [r11 + r15]
    r13 = t71;

    // 0x1417562b9: mov esi, r13d
    rsi = t71;

    // 0x1417562c5: mov eax, r15d
    rax = t72;

    // 0x1417562c8: and eax, r8d
    rax = t73;

    // 0x1417562cb: and esi, r8d
    rsi = t74;

    // 0x1417562d1: mov rcx, r11
    rcx = v6261;

    // 0x1417562d8: mov r10, r15
    r10 = v6664;

    // 0x1417562db: shr r10, 0x15
    r10 = t75;

    // 0x1417562df: mov edx, r10d
    rdx = t76;

    // 0x1417562e2: and edx, r8d
    rdx = t77;

    // 0x1417562e5: lea r9d, [rcx + r10]
    r9 = t78;

    // 0x1417562e9: or r10d, ecx
    r10 = t79;

    // 0x1417562fa: seta al
    rax = t80;

    // 0x141756300: add r9d, r11d
    r9 = t78;

    // 0x141756303: mov esi, r9d
    rsi = t78;

    // 0x141756309: sub r9d, eax
    r9 = t81;

    // 0x14175630c: mov edi, r9d
    rdi = t81;

    // 0x14175630f: shl r9, 0x15
    r9 = t82;

    // 0x141756313: or r13, r9
    r13 = v6825;

    // 0x141756316: and esi, r8d
    rsi = t83;

    // 0x141756319: and edi, r8d
    rdi = t84;

    // 0x14175631c: shr r15, 0x2a
    r15 = t85;

    // 0x141756320: mov eax, r15d
    rax = t86;

    // 0x141756323: and eax, r8d
    rax = t87;

    // 0x14175632d: lea eax, [r14 + r15]
    rax = t88;

    // 0x141756331: or r15d, r14d
    r15 = t89;

    // 0x14175635c: seta r11b
    r11 = t90;

    // 0x141756360: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3624;

    // 0x141756367: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3945;

    // 0x14175636b: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4303;

    // 0x141756376: mov edi, dword ptr [rbp - 0x38]
    rdi = t91;

    // 0x141756379: add r10d, edi
    r10 = t92;

    // 0x14175637c: neg r10d
    r10 = t93;

    // 0x141756388: sete sil
    rsi = t94;

    // 0x141756396: and r9, r13
    r9 = t95;

    // 0x141756399: mov r13d, esi
    r13 = t96;

    // 0x14175639c: and r13d, edi
    r13 = t97;

    // 0x14175639f: or r13d, r11d
    r13 = t98;

    // 0x1417563a2: add eax, ecx
    rax = t88;

    // 0x1417563a4: mov edi, eax
    rdi = t88;

    // 0x1417563a6: and edi, r8d
    rdi = t99;

    // 0x1417563ac: sub eax, r13d
    rax = t100;

    // 0x1417563af: and r8d, eax
    r8 = t101;

    // 0x1417563b2: shl rax, 0x2a
    rax = t102;

    // 0x1417563b6: or r9, rax
    r9 = t103;

    // 0x1417563b9: mov r12, qword ptr [rbp - 0x98]
    r12 = v4795;

    // 0x1417563c4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4752;

    // 0x1417563cb: shr r10, 0x3f
    r10 = t104;

    // 0x1417563cf: mov eax, r10d
    rax = t105;

    // 0x1417563d2: xor al, r12b
    rax = t106;

    // 0x1417563d5: or r10b, r12b
    r10 = v7129;

    // 0x1417563d8: xor r10b, al
    r10 = t107;

    // 0x1417563db: mov r12, r10
    r12 = v7153;

    // 0x1417563e1: seta r10b
    r10 = t108;

    // 0x1417563f6: sete al
    rax = t109;

    // 0x1417563f9: and al, bl
    rax = t110;

    // 0x1417563fb: or al, r10b
    rax = t110;

    // 0x1417563fe: xor al, r12b
    rax = t111;

    // 0x141756404: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x14175640b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6223;

    // 0x141756413: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6505;

    // 0x14175641f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6641;

    // 0x141756428: seta cl
    rcx = t112;

    // 0x14175642b: and sil, byte ptr [rbp - 0x38]
    rsi = t113;

    // 0x14175642f: or r11b, sil
    r11 = t114;

    // 0x141756432: add r13d, r15d
    r13 = t115;

    // 0x141756435: neg r13d
    r13 = t116;

    // 0x14175643f: sete dl
    rdx = t117;

    // 0x141756442: and dl, r11b
    rdx = t118;

    // 0x141756445: or dl, cl
    rdx = t119;

    // 0x141756447: xor dl, al
    rdx = t120;

    // 0x141756449: movzx eax, dl
    rax = t121;

    // 0x14175644c: shl rax, 0x3f
    rax = t122;

    // 0x141756450: btr r9, 0x3f
    r9 = t123;

    // 0x141756455: or r9, rax
    r9 = t124;

    // 0x141756458: mov r14, r9
    r14 = v7351;

    // 0x14175645b: mov rax, qword ptr [rbp - 0x48]
    rax = v5256;

    // 0x14175645f: mov rcx, qword ptr [rbp - 8]
    rcx = v4683;

    // 0x141756477: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5679;

    // 0x141756490: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5163;

    // 0x141756497: imul rcx, r13
    rcx = v7401;

    // 0x1417564a9: mov r11, qword ptr [rbp - 0x50]
    r11 = v5227;

    // 0x1417564ad: imul r15, r11
    r15 = v7417;

    // 0x1417564c1: mov r10, qword ptr [rbp - 0x40]
    r10 = v5591;

    // 0x1417564c9: sub rcx, rdx
    rcx = v7425;

    // 0x1417564e5: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6054;

    // 0x1417564ec: or rdi, r8
    rdi = v7473;

    // 0x1417564ef: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6211;

    // 0x1417564f6: or r10, rsi
    r10 = v7482;

    // 0x1417564f9: or r10, rdi
    r10 = v7475;

    // 0x1417564fc: or r10, r11
    r10 = v7419;

    // 0x1417564ff: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3267;

    // 0x141756506: or r11, r10
    r11 = v7498;

    // 0x141756509: or r11, qword ptr [rbp - 0x20]
    r11 = v7507;

    // 0x14175650d: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4726;

    // 0x141756514: sub rbx, r14
    rbx = t125;

    // 0x141756517: imul rbx, r11
    rbx = v7523;

    // 0x14175651b: add rbx, r14
    rbx = t126;

    // 0x141756530: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2820;

    // 0x14175653f: or rbx, qword ptr [rbp - 0x118]
    rbx = v3186;

    // 0x141756546: or rbx, rsi
    rbx = v7576;

    // 0x141756549: or rbx, rdi
    rbx = v7583;

    // 0x14175654c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2807;

    // 0x141756550: mov r14, qword ptr [rbp - 0x110]
    r14 = v4194;

    // 0x141756557: sub rdi, r14
    rdi = t127;

    // 0x14175655a: imul rdi, rbx
    rdi = v7601;

    // 0x14175655e: add rdi, r14
    rdi = t128;

    // 0x141756569: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4330;

    // 0x141756570: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4739;

    // 0x141756577: sub rbx, rdi
    rbx = t129;

    // 0x14175657d: imul r10, rbx
    r10 = v7636;

    // 0x141756581: add r10, rdi
    r10 = t130;

    // 0x14175658c: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4778;

    // 0x141756593: mov r10, qword ptr [rbp - 0x78]
    r10 = v4880;

    // 0x141756597: sub rbx, r10
    rbx = v7674;

    // 0x14175659a: mov r14, qword ptr [rbp - 0x68]
    r14 = v6559;

    // 0x14175659e: imul r14, rbx
    r14 = v7678;

    // 0x1417565a2: sub r11, r10
    r11 = v7558;

    // 0x1417565a5: sub r11, r14
    r11 = t131;

    // 0x1417565b2: add rdi, r11
    rdi = t132;

    // 0x1417565b5: add r10, r14
    r10 = v7688;

    // 0x1417565b8: sub rbx, r14
    rbx = t133;

    // 0x1417565bb: mov r14, r8
    r14 = v7473;

    // 0x1417565c2: add r10, rdi
    r10 = v7718;

    // 0x1417565c5: sub rbx, rdi
    rbx = v7726;

    // 0x1417565c8: mov r11, rsi
    r11 = v7482;

    // 0x1417565cf: add rbx, r10
    rbx = v7740;

    // 0x1417565da: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6129;

    // 0x1417565e5: sub rsi, rax
    rsi = v7783;

    // 0x1417565f5: add rax, qword ptr [rbp - 0x30]
    rax = v7364;

    // 0x14175660a: add r8, rdi
    r8 = v7819;

    // 0x141756623: add rax, qword ptr [rbp - 0x70]
    rax = t134;

    // 0x141756639: imul rax, r13
    rax = v7879;

    // 0x14175663d: sub rcx, r9
    rcx = v7449;

    // 0x141756651: sub rcx, rdi
    rcx = v7885;

    // 0x14175666f: add rax, rdx
    rax = v7937;

    // 0x141756672: add rax, r9
    rax = v7945;

    // 0x141756675: add rax, rdi
    rax = v7953;

    // 0x141756678: add rax, rcx
    rax = v7961;

    // 0x141756693: pop rbp
    rbp = v2057;

    // 0x1400f17af: mov rbp, rsp
    rbp = v8008;

    // 0x1400f17b9: mov r11, qword ptr [r12 + 0x198]
    r11 = v7831;

    // 0x1400f1818: imul rcx, r10
    rcx = v8109;

    // 0x1400f1840: mov rbx, rdi
    rbx = v8152;

    // 0x1400f1843: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x1400f1855: mov rsi, rdx
    rsi = v8160;

    // 0x1400f1875: add rax, rdi
    rax = v8208;

    // 0x1400f18a2: imul rcx, r10
    rcx = v8252;

    // 0x1400f18d3: imul rdi, r10
    rdi = v8300;

    // 0x1400f18ea: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1400f1906: add r14, rsi
    r14 = v8371;

    // 0x1400f192e: mov r14, rbx
    r14 = v8154;

    // 0x1400f1935: mov r9, rdi
    r9 = v8425;

    // 0x1400f194b: mov rbx, rdi
    rbx = v8461;

    // 0x1400f1955: mov rsi, qword ptr [r12]
    rsi = v7234;

    // 0x1400f195d: mov rsi, qword ptr [r12 + 8]
    rsi = v7247;

    // 0x1400f1966: mov rsi, qword ptr [r12 + 0x30]
    rsi = v7260;

    // 0x1400f196f: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1400f197b: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v7535;

    // 0x1400f198a: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v7613;

    // 0x1400f1992: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1400f19a1: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1400f19ad: mov rsi, qword ptr [r12 + 0x170]
    rsi = v7762;

    // 0x1400f19de: sub rax, r9
    rax = v8606;

    // 0x1400f19ee: add r9, rdx
    r9 = v8340;

    // 0x1400f19f5: mov r12, rbx
    r12 = v8463;

    // 0x1400f19ff: add r9, rcx
    r9 = v8632;

    // 0x1400f1a30: mov r8, rdi
    r8 = v8541;

    // 0x1400f1a33: mov rcx, rdi
    rcx = v8541;

    // 0x1400f1a36: shr rcx, 0x26
    rcx = t135;

    // 0x1400f1a44: mov rax, rcx
    rax = v8716;

    // 0x1400f1a47: mul rdx
    rax = t136;
    rdx = t137;

    // 0x1400f1a4a: mov rsi, rax
    rsi = v8727;

    // 0x1400f1a4d: imul edi, ecx, 0x181
    rdi = t138;

    // 0x1400f1a53: add edi, edx
    rdi = t139;

    // 0x1400f1a55: imul r9, r10
    r9 = v8704;

    // 0x1400f1a63: mov rax, r8
    rax = v8712;

    // 0x1400f1a66: and rax, rcx
    rax = t140;

    // 0x1400f1a73: mul rdx
    rax = t141;
    rdx = t142;

    // 0x1400f1a76: add rax, rsi
    rax = t143;

    // 0x1400f1a79: adc edx, edi
    rdx = t144;

    // 0x1400f1a85: lea r15, [rax + rsi]
    r15 = t145;

    // 0x1400f1a93: and rsi, rax
    rsi = t146;

    // 0x1400f1a96: add rsi, rsi
    rsi = t147;

    // 0x1400f1a99: mov rdi, r15
    rdi = v8789;

    // 0x1400f1a9c: sub r15, rsi
    r15 = t148;

    // 0x1400f1a9f: mov rsi, rax
    rsi = v8770;

    // 0x1400f1aa2: shr rsi, 0x26
    rsi = t149;

    // 0x1400f1aa6: shl edx, 0x1a
    rdx = t150;

    // 0x1400f1aa9: or edx, esi
    rdx = t151;

    // 0x1400f1aab: mov rsi, rax
    rsi = v8770;

    // 0x1400f1aae: and rsi, rcx
    rsi = t152;

    // 0x1400f1ab1: and rdi, rcx
    rdi = t153;

    // 0x1400f1ab4: shr rax, 0x25
    rax = t154;

    // 0x1400f1ab8: and eax, 0x1a39f73
    rax = t155;

    // 0x1400f1ac0: adc edx, 0
    rdx = t156;

    // 0x1400f1ac3: and r15, rcx
    r15 = t157;

    // 0x1400f1ac9: sbb edx, eax
    rdx = t158;

    // 0x1400f1acb: add edx, 0x2d1cfb9
    rdx = t159;

    // 0x1400f1ad1: shl rdx, 0x26
    rdx = t160;

    // 0x1400f1ad5: or rdx, r15
    rdx = t161;

    // 0x1400f1ae6: mov rcx, rdx
    rcx = v8931;

    // 0x1400f1ae9: sub rcx, rax
    rcx = t162;

    // 0x1400f1af6: add rdx, rcx
    rdx = t163;

    // 0x1400f1b0d: sub rcx, rdx
    rcx = v8988;

    // 0x1400f1b1d: add rdx, rax
    rdx = v8957;

    // 0x1400f1b31: add rax, rsi
    rax = v9028;

    // 0x1400f1b42: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8584;

    // 0x1400f1b46: mov rsi, rbx
    rsi = v9061;

    // 0x1400f1b49: xor rsi, rax
    rsi = v9059;

    // 0x1400f1b50: mov rcx, rsi
    rcx = v9072;

    // 0x1400f1b57: mov rdx, rsi
    rdx = v9072;

    // 0x1400f1b6b: mov r9, rbx
    r9 = v9061;

    // 0x1400f1b6e: mov r14, rbx
    r14 = v9061;

    // 0x1400f1b71: xor r9, rdi
    r9 = v9101;

    // 0x1400f1b78: mov rcx, r9
    rcx = v9114;

    // 0x1400f1b7f: mov rbx, r9
    rbx = v9114;

    // 0x1400f1b86: shr rbx, cl
    rbx = v9129;

    // 0x1400f1bb1: mov rdi, r14
    rdi = v9105;

    // 0x1400f1bb4: xor rdi, rsi
    rdi = v9182;

    // 0x1400f1bbb: mov rcx, rdi
    rcx = v9193;

    // 0x1400f1bc2: mov r9, rdi
    r9 = v9193;

    // 0x1400f1bed: mov r9, r14
    r9 = v9105;

    // 0x1400f1bf0: xor r9, rsi
    r9 = v9249;

    // 0x1400f1bf7: mov rcx, r9
    rcx = v9260;

    // 0x1400f1bfe: mov rbx, r9
    rbx = v9260;

    // 0x1400f1c32: mov r9, r14
    r9 = v9105;

    // 0x1400f1c35: xor r9, rdi
    r9 = v9332;

    // 0x1400f1c3c: mov rcx, r9
    rcx = v9343;

    // 0x1400f1c43: mov rbx, r9
    rbx = v9343;

    // 0x1400f1c69: mov rbx, rdx
    rbx = v9407;

    // 0x1400f1c76: mov r12, r8
    r12 = v8712;

    // 0x1400f1c79: mov rdi, r8
    rdi = v8712;

    // 0x1400f1c7c: xor rdi, rdx
    rdi = t164;

    // 0x1400f1c7f: imul rdi, rdx
    rdi = t165;

    // 0x1400f1c83: mov rcx, rdi
    rcx = v9424;

    // 0x1400f1c86: shr rcx, 0x3c
    rcx = t166;

    // 0x1400f1c8a: mov r9, rdi
    r9 = v9424;

    // 0x1400f1c8d: shr r9, 0x20
    r9 = t167;

    // 0x1400f1c91: shr r9, cl
    r9 = t168;

    // 0x1400f1c96: mov r14, rbx
    r14 = v9453;

    // 0x1400f1ca0: xor r9, rdi
    r9 = t169;

    // 0x1400f1ca3: imul r9, rdx
    r9 = t170;

    // 0x1400f1cb1: mov rsi, r8
    rsi = v8712;

    // 0x1400f1cb4: xor rsi, rdx
    rsi = t171;

    // 0x1400f1cb7: imul rsi, rdx
    rsi = t172;

    // 0x1400f1cbb: mov rcx, rsi
    rcx = v9495;

    // 0x1400f1cbe: shr rcx, 0x3c
    rcx = t173;

    // 0x1400f1cc2: mov rdi, rsi
    rdi = v9495;

    // 0x1400f1cc5: shr rdi, 0x20
    rdi = t174;

    // 0x1400f1cc9: shr rdi, cl
    rdi = t175;

    // 0x1400f1ccc: xor rdi, rsi
    rdi = t176;

    // 0x1400f1ccf: imul rdi, rdx
    rdi = t177;

    // 0x1400f1cd3: xor rdi, r9
    rdi = t178;

    // 0x1400f1ce0: xor rsi, rdi
    rsi = t179;

    // 0x1400f1ced: mov rdi, r8
    rdi = v8712;

    // 0x1400f1cf0: xor rdi, rdx
    rdi = t180;

    // 0x1400f1cf3: imul rdi, rdx
    rdi = t181;

    // 0x1400f1cf7: mov rcx, rdi
    rcx = v9562;

    // 0x1400f1cfa: shr rcx, 0x3c
    rcx = t182;

    // 0x1400f1cfe: mov rbx, rdi
    rbx = v9562;

    // 0x1400f1d01: shr rbx, 0x20
    rbx = t183;

    // 0x1400f1d05: shr rbx, cl
    rbx = t184;

    // 0x1400f1d08: xor rbx, rdi
    rbx = t185;

    // 0x1400f1d0b: imul rbx, rdx
    rbx = t186;

    // 0x1400f1d0f: xor rbx, r9
    rbx = t187;

    // 0x1400f1d1c: xor rcx, rbx
    rcx = t188;

    // 0x1400f1d23: mov r13, r11
    r13 = v8030;

    // 0x1400f1d43: sub rdx, rax
    rdx = v9657;

    // 0x1400f1d46: imul rdx, rdi
    rdx = v9659;

    // 0x1400f1d4a: or rcx, rsi
    rcx = t189;

    // 0x1400f1d4d: sete bl
    rbx = t190;

    // 0x1400f1d5a: mov r14, r8
    r14 = v8712;

    // 0x1400f1d5d: xor r14, rsi
    r14 = t191;

    // 0x1400f1d60: imul r14, rsi
    r14 = t192;

    // 0x1400f1d64: mov rcx, r14
    rcx = v9691;

    // 0x1400f1d67: shr rcx, 0x3c
    rcx = t193;

    // 0x1400f1d6b: mov rdi, r14
    rdi = v9691;

    // 0x1400f1d6e: shr rdi, 0x20
    rdi = t194;

    // 0x1400f1d72: shr rdi, cl
    rdi = t195;

    // 0x1400f1d75: xor rdi, r14
    rdi = t196;

    // 0x1400f1d78: imul rdi, rsi
    rdi = t197;

    // 0x1400f1d7c: and r10b, bl
    r10 = t198;

    // 0x1400f1d7f: xor rdi, r9
    rdi = t199;

    // 0x1400f1d91: sete sil
    rsi = t200;

    // 0x1400f1d95: mov r8, rsi
    r8 = v9762;

    // 0x1400f1d98: movzx esi, r10b
    rsi = t201;

    // 0x1400f1da6: mov r10, r12
    r10 = v9413;

    // 0x1400f1da9: xor r10, rdi
    r10 = t202;

    // 0x1400f1dac: imul r10, rdi
    r10 = t203;

    // 0x1400f1db0: mov rcx, r10
    rcx = v9781;

    // 0x1400f1db3: shr rcx, 0x3c
    rcx = t204;

    // 0x1400f1db7: mov r11, r10
    r11 = v9781;

    // 0x1400f1dba: shr r11, 0x20
    r11 = t205;

    // 0x1400f1dbe: shr r11, cl
    r11 = t206;

    // 0x1400f1dc1: and r8d, esi
    r8 = t207;

    // 0x1400f1dc8: xor r11, r10
    r11 = t208;

    // 0x1400f1dcb: imul r11, rdi
    r11 = t209;

    // 0x1400f1dcf: xor r11, r9
    r11 = t210;

    // 0x1400f1dd9: add rdx, rax
    rdx = v9667;

    // 0x1400f1ddc: mov rax, r11
    rax = v9840;

    // 0x1400f1ddf: sub rax, rdx
    rax = t211;

    // 0x1400f1dec: add rbx, rax
    rbx = t212;

    // 0x1400f1def: imul rbx, r8
    rbx = t213;

    // 0x1400f1df3: add rbx, rdx
    rbx = t214;

    // 0x1400f1e00: mov r15, qword ptr [rbp - 0x18]
    r15 = v8556;

    // 0x1400f1e04: mov rax, r15
    rax = v9900;

    // 0x1400f1e07: xor rax, rsi
    rax = t215;

    // 0x1400f1e0a: imul rax, rsi
    rax = t216;

    // 0x1400f1e0e: mov rcx, rax
    rcx = v9911;

    // 0x1400f1e11: shr rcx, 0x3c
    rcx = t217;

    // 0x1400f1e15: mov rdx, rax
    rdx = v9911;

    // 0x1400f1e18: shr rdx, 0x20
    rdx = t218;

    // 0x1400f1e1c: shr rdx, cl
    rdx = t219;

    // 0x1400f1e1f: xor rdx, rax
    rdx = t220;

    // 0x1400f1e2c: mov r9, r15
    r9 = v9900;

    // 0x1400f1e2f: xor r9, rdi
    r9 = t221;

    // 0x1400f1e32: imul r9, rdi
    r9 = t222;

    // 0x1400f1e36: mov rcx, r9
    rcx = v9958;

    // 0x1400f1e39: shr rcx, 0x3c
    rcx = t223;

    // 0x1400f1e3d: mov rax, r9
    rax = v9958;

    // 0x1400f1e40: shr rax, 0x20
    rax = t224;

    // 0x1400f1e44: shr rax, cl
    rax = t225;

    // 0x1400f1e47: imul rdx, rsi
    rdx = t226;

    // 0x1400f1e4b: xor rax, r9
    rax = t227;

    // 0x1400f1e4e: imul rax, rdi
    rax = t228;

    // 0x1400f1e52: xor rdx, rax
    rdx = t229;

    // 0x1400f1e5f: mov rdi, r15
    rdi = v9900;

    // 0x1400f1e62: xor rdi, rsi
    rdi = t230;

    // 0x1400f1e65: imul rdi, rsi
    rdi = t231;

    // 0x1400f1e69: mov rcx, rdi
    rcx = v10020;

    // 0x1400f1e6c: shr rcx, 0x3c
    rcx = t232;

    // 0x1400f1e70: mov r9, rdi
    r9 = v10020;

    // 0x1400f1e73: shr r9, 0x20
    r9 = t233;

    // 0x1400f1e77: shr r9, cl
    r9 = t234;

    // 0x1400f1e84: xor rcx, rdx
    rcx = t235;

    // 0x1400f1e87: mov rdx, rcx
    rdx = v10051;

    // 0x1400f1e91: xor r9, rdi
    r9 = t236;

    // 0x1400f1e94: imul r9, rsi
    r9 = t237;

    // 0x1400f1e98: xor r9, rax
    r9 = t238;

    // 0x1400f1ea5: xor rsi, r9
    rsi = t239;

    // 0x1400f1eb9: mov r8, qword ptr [rbp - 0x10]
    r8 = v8154;

    // 0x1400f1eca: sub rdi, rbx
    rdi = t240;

    // 0x1400f1ed8: mov r10, rdi
    r10 = v10154;

    // 0x1400f1edb: mov rcx, rdx
    rcx = v10058;

    // 0x1400f1ede: or rcx, rsi
    rcx = t241;

    // 0x1400f1ee1: sete sil
    rsi = t242;

    // 0x1400f1eef: mov rdi, r15
    rdi = v9900;

    // 0x1400f1ef2: xor rdi, rdx
    rdi = t243;

    // 0x1400f1ef5: imul rdi, rdx
    rdi = t244;

    // 0x1400f1ef9: mov rcx, rdi
    rcx = v10182;

    // 0x1400f1efc: shr rcx, 0x3c
    rcx = t245;

    // 0x1400f1f00: mov r9, rdi
    r9 = v10182;

    // 0x1400f1f03: shr r9, 0x20
    r9 = t246;

    // 0x1400f1f07: shr r9, cl
    r9 = t247;

    // 0x1400f1f0a: and sil, r8b
    rsi = t248;

    // 0x1400f1f0d: xor r9, rdi
    r9 = t249;

    // 0x1400f1f10: imul r9, rdx
    r9 = t250;

    // 0x1400f1f14: xor r9, rax
    r9 = t251;

    // 0x1400f1f23: xor rdx, r9
    rdx = t252;

    // 0x1400f1f2d: sete cl
    rcx = t253;

    // 0x1400f1f30: mov r8, rcx
    r8 = v10263;

    // 0x1400f1f3d: mov r9, r15
    r9 = v9900;

    // 0x1400f1f40: xor r9, rdi
    r9 = t254;

    // 0x1400f1f43: imul r9, rdi
    r9 = t255;

    // 0x1400f1f47: mov rcx, r9
    rcx = v10278;

    // 0x1400f1f4a: shr rcx, 0x3c
    rcx = t256;

    // 0x1400f1f4e: mov rdx, r9
    rdx = v10278;

    // 0x1400f1f51: shr rdx, 0x20
    rdx = t257;

    // 0x1400f1f55: shr rdx, cl
    rdx = t258;

    // 0x1400f1f63: xor rdx, r9
    rdx = t259;

    // 0x1400f1f66: imul rdx, rdi
    rdx = t260;

    // 0x1400f1f6a: xor rdx, rax
    rdx = t261;

    // 0x1400f1f6d: sub rdx, rbx
    rdx = t262;

    // 0x1400f1f74: sub rdx, r10
    rdx = v10345;

    // 0x1400f1f81: mov r9, r12
    r9 = v9413;

    // 0x1400f1f84: mov rsi, r12
    rsi = v9413;

    // 0x1400f1f87: xor rsi, rax
    rsi = t263;

    // 0x1400f1f8a: imul rsi, rax
    rsi = t264;

    // 0x1400f1f8e: mov rcx, rsi
    rcx = v10385;

    // 0x1400f1f91: shr rcx, 0x3c
    rcx = t265;

    // 0x1400f1f95: mov rdi, rsi
    rdi = v10385;

    // 0x1400f1f98: shr rdi, 0x20
    rdi = t266;

    // 0x1400f1f9c: shr rdi, cl
    rdi = t267;

    // 0x1400f1fa9: add r11, rdx
    r11 = t268;

    // 0x1400f1fac: xor rdi, rsi
    rdi = t269;

    // 0x1400f1faf: imul rdi, rax
    rdi = t270;

    // 0x1400f1fbd: mov rsi, r12
    rsi = v9413;

    // 0x1400f1fc0: xor rsi, rax
    rsi = t271;

    // 0x1400f1fc3: imul rsi, rax
    rsi = t272;

    // 0x1400f1fc7: mov rcx, rsi
    rcx = v10446;

    // 0x1400f1fca: shr rcx, 0x3c
    rcx = t273;

    // 0x1400f1fce: mov rdx, rsi
    rdx = v10446;

    // 0x1400f1fd1: shr rdx, 0x20
    rdx = t274;

    // 0x1400f1fd5: shr rdx, cl
    rdx = t275;

    // 0x1400f1fd8: xor rdx, rsi
    rdx = t276;

    // 0x1400f1fdb: imul rdx, rax
    rdx = t277;

    // 0x1400f1fdf: xor rdi, rdx
    rdi = t278;

    // 0x1400f1fec: xor rsi, rdi
    rsi = t279;

    // 0x1400f1ff9: mov rdi, r12
    rdi = v9413;

    // 0x1400f1ffc: xor rdi, rax
    rdi = t280;

    // 0x1400f1fff: imul rdi, rax
    rdi = t281;

    // 0x1400f2003: mov rcx, rdi
    rcx = v10513;

    // 0x1400f2006: shr rcx, 0x3c
    rcx = t282;

    // 0x1400f200a: mov r14, rdi
    r14 = v10513;

    // 0x1400f200d: shr r14, 0x20
    r14 = t283;

    // 0x1400f2011: shr r14, cl
    r14 = t284;

    // 0x1400f2014: xor r14, rdi
    r14 = t285;

    // 0x1400f2017: imul r14, rax
    r14 = t286;

    // 0x1400f201b: xor r14, rdx
    r14 = t287;

    // 0x1400f2028: xor rcx, r14
    rcx = t288;

    // 0x1400f202f: mov r8, qword ptr [rbp - 0x98]
    r8 = v8463;

    // 0x1400f203c: add r10, r11
    r10 = v10569;

    // 0x1400f203f: add r10, rbx
    r10 = v9890;

    // 0x1400f204c: sub rdi, r10
    rdi = t289;

    // 0x1400f205b: or rcx, rsi
    rcx = t290;

    // 0x1400f2068: mov rax, qword ptr [rbp - 0x20]
    rax = v8379;

    // 0x1400f2074: sete sil
    rsi = t291;

    // 0x1400f2082: mov rax, r12
    rax = v9413;

    // 0x1400f208c: xor rax, r14
    rax = t292;

    // 0x1400f208f: imul rax, r14
    rax = t293;

    // 0x1400f2093: mov rcx, rax
    rcx = v10675;

    // 0x1400f2096: shr rcx, 0x3c
    rcx = t294;

    // 0x1400f209a: mov r13, rax
    r13 = v10675;

    // 0x1400f209d: shr r13, 0x20
    r13 = t295;

    // 0x1400f20a1: shr r13, cl
    r13 = t296;

    // 0x1400f20ae: mov r15, qword ptr [rbp - 0x30]
    r15 = v8657;

    // 0x1400f20b2: mov r12, qword ptr [rbp - 0x28]
    r12 = v9040;

    // 0x1400f20ba: and sil, r8b
    rsi = t297;

    // 0x1400f20bd: xor r13, rax
    r13 = t298;

    // 0x1400f20c0: imul r13, r14
    r13 = t299;

    // 0x1400f20c4: xor r13, rdx
    r13 = t300;

    // 0x1400f20d9: sete cl
    rcx = t301;

    // 0x1400f20e2: mov r14, rcx
    r14 = v10762;

    // 0x1400f20ef: xor r9, rax
    r9 = t302;

    // 0x1400f20f2: imul r9, rax
    r9 = t303;

    // 0x1400f20f6: mov rcx, r9
    rcx = v10780;

    // 0x1400f20f9: shr rcx, 0x3c
    rcx = t304;

    // 0x1400f20fd: mov r13, r9
    r13 = v10780;

    // 0x1400f2100: shr r13, 0x20
    r13 = t305;

    // 0x1400f2104: shr r13, cl
    r13 = t306;

    // 0x1400f2107: xor r13, r9
    r13 = t307;

    // 0x1400f210a: imul r13, rax
    r13 = t308;

    // 0x1400f210e: xor r13, rdx
    r13 = t309;

    // 0x1400f2111: sub r13, rbx
    r13 = t310;

    // 0x1400f2114: sub r13, qword ptr [rbp - 0x80]
    r13 = v10827;

    // 0x1400f2118: sub r13, r11
    r13 = v10835;

    // 0x1400f211b: sub r13, rdi
    r13 = v10843;

    // 0x1400f2128: add rax, r13
    rax = t311;

    // 0x1400f212b: add r10, qword ptr [rbp - 0x78]
    r10 = t312;

    // 0x1400f212f: add r10, rdi
    r10 = v10869;

    // 0x1400f2136: add r10, rax
    r10 = v10877;

    // 0x1400f2139: mov r13, r10
    r13 = v10889;

    // 0x1400f2146: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9622;

    // 0x1400f215f: mov rdi, rsi
    rdi = v10901;

    // 0x1400f2168: mov r9, qword ptr [rbp - 0x70]
    r9 = v8584;

    // 0x1400f216c: mov rsi, r9
    rsi = v10938;

    // 0x1400f217a: mov rdi, r9
    rdi = v10938;

    // 0x1400f2180: sub rdi, rsi
    rdi = v10968;

    // 0x1400f2188: add rdi, rsi
    rdi = v10942;

    // 0x1400f218b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8489;

    // 0x1400f218f: sub rcx, rdi
    rcx = v10995;

    // 0x1400f2192: mov r11, qword ptr [rbp - 0x60]
    r11 = v9811;

    // 0x1400f2196: mov rsi, r11
    rsi = v11005;

    // 0x1400f2199: imul rsi, rcx
    rsi = t313;

    // 0x1400f219d: mov r10, qword ptr [rbp - 0x10]
    r10 = v10309;

    // 0x1400f21a1: or r10, qword ptr [rbp - 0x68]
    r10 = v10141;

    // 0x1400f21a5: mov r8, qword ptr [rbp - 0x38]
    r8 = v8515;

    // 0x1400f21a9: sub r8, rdi
    r8 = v11022;

    // 0x1400f21ac: sub r8, rsi
    r8 = t314;

    // 0x1400f21b7: sub rax, rdi
    rax = v10903;

    // 0x1400f21ba: sub rax, rsi
    rax = t315;

    // 0x1400f21bd: add rsi, r8
    rsi = v11009;

    // 0x1400f21c0: sub rax, r8
    rax = v11063;

    // 0x1400f21cd: add r8, rax
    r8 = t316;

    // 0x1400f21d0: lea rax, [rsi + rdi]
    rax = v11071;

    // 0x1400f21d4: sub rcx, rsi
    rcx = t317;

    // 0x1400f21d7: mov r12, qword ptr [rbp - 0x58]
    r12 = v10610;

    // 0x1400f21df: add rax, r8
    rax = v11097;

    // 0x1400f21e2: sub rcx, r8
    rcx = v11099;

    // 0x1400f21e5: mov r8, r14
    r8 = v10769;

    // 0x1400f21ec: add rcx, rax
    rcx = v11113;

    // 0x1400f21f3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8502;

    // 0x1400f21f7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8556;

    // 0x1400f21fb: sub rcx, rdi
    rcx = t318;

    // 0x1400f21fe: mov r14, r10
    r14 = v11015;

    // 0x1400f2201: or r14, r11
    r14 = v11005;

    // 0x1400f2204: mov rax, r14
    rax = v11168;

    // 0x1400f2207: imul rax, rcx
    rax = t319;

    // 0x1400f220b: sub rdx, rdi
    rdx = t320;

    // 0x1400f220e: sub rdx, rax
    rdx = t321;

    // 0x1400f221b: add rsi, rdx
    rsi = t322;

    // 0x1400f221e: lea rdx, [rax + rdi]
    rdx = t323;

    // 0x1400f2222: sub rcx, rax
    rcx = t324;

    // 0x1400f2229: add rdx, rsi
    rdx = v11207;

    // 0x1400f222c: mov rax, rcx
    rax = v11209;

    // 0x1400f222f: sub rax, rsi
    rax = v11229;

    // 0x1400f2236: mov r10, r8
    r10 = v11129;

    // 0x1400f223d: add rax, rdx
    rax = v11221;

    // 0x1400f2244: mov rdi, r9
    rdi = v10938;

    // 0x1400f2247: mov rax, r9
    rax = v10938;

    // 0x1400f224a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v8543;

    // 0x1400f2251: or rax, rsi
    rax = v11279;

    // 0x1400f2254: lea rbx, [r9 + rsi]
    rbx = v11279;

    // 0x1400f2258: mov rdx, rbx
    rdx = v11288;

    // 0x1400f225b: sub rdx, rax
    rdx = t325;

    // 0x1400f2268: lea rax, [r15 + r13]
    rax = t326;

    // 0x1400f226c: add rax, 0xec653
    rax = t327;

    // 0x1400f2276: add r13, r15
    r13 = t328;

    // 0x1400f2287: mov r11, rsi
    r11 = v11279;

    // 0x1400f228a: and r11, r8
    r11 = t329;

    // 0x1400f228d: mov r13, rbx
    r13 = v11288;

    // 0x1400f2290: and r13, r8
    r13 = t330;

    // 0x1400f2297: mov rax, rsi
    rax = v11279;

    // 0x1400f229a: shr rax, 0x2a
    rax = t331;

    // 0x1400f22a1: or ecx, eax
    rcx = t332;

    // 0x1400f22a6: adc r9d, eax
    r9 = t333;

    // 0x1400f22a9: and r8, rdx
    r8 = t334;

    // 0x1400f22af: sbb r9d, ecx
    r9 = t335;

    // 0x1400f22b2: shl r9, 0x2a
    r9 = t336;

    // 0x1400f22b6: or r9, r8
    r9 = t337;

    // 0x1400f22c3: mov rcx, rsi
    rcx = v11279;

    // 0x1400f22c6: and rcx, rax
    rcx = t338;

    // 0x1400f22c9: and rbx, rax
    rbx = t339;

    // 0x1400f22cc: mov r8, rsi
    r8 = v11279;

    // 0x1400f22cf: shr r8, 0x24
    r8 = t340;

    // 0x1400f22da: or r11d, r8d
    r11 = t341;

    // 0x1400f22e0: adc edi, r8d
    rdi = t342;

    // 0x1400f22e3: and rdx, rax
    rdx = t343;

    // 0x1400f22e9: sbb edi, r11d
    rdi = t344;

    // 0x1400f22ec: shl rdi, 0x24
    rdi = t345;

    // 0x1400f22f0: or rdi, rdx
    rdi = t346;

    // 0x1400f22f3: mov rax, rdi
    rax = v11535;

    // 0x1400f22f6: mov r13, rdi
    r13 = v11535;

    // 0x1400f22f9: sub rax, r9
    rax = t347;

    // 0x1400f22fc: imul rax, qword ptr [rbp - 0x40]
    rax = v11546;

    // 0x1400f2301: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8528;

    // 0x1400f2308: sub rdx, r9
    rdx = t348;

    // 0x1400f230b: lea rcx, [rax + r9]
    rcx = t349;

    // 0x1400f230f: sub rdx, rax
    rdx = t350;

    // 0x1400f2312: mov rax, rdx
    rax = v11570;

    // 0x1400f2315: mov rbx, r10
    rbx = v11243;

    // 0x1400f2318: or rbx, r12
    rbx = v11107;

    // 0x1400f231b: mov rdi, qword ptr [rbp - 0x68]
    rdi = v10141;

    // 0x1400f231f: mov rdx, rdi
    rdx = v11589;

    // 0x1400f2322: mov r12, qword ptr [rbp - 0x60]
    r12 = v9811;

    // 0x1400f2326: or rdx, r12
    rdx = v11593;

    // 0x1400f2329: or rdx, rbx
    rdx = v11595;

    // 0x1400f232c: or rdx, qword ptr [rbp - 0x10]
    rdx = v11602;

    // 0x1400f2330: imul rdx, rax
    rdx = t351;

    // 0x1400f2334: add rdx, rcx
    rdx = t352;

    // 0x1400f2337: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10245;

    // 0x1400f233e: or rcx, qword ptr [rbp - 0xa8]
    rcx = t353;

    // 0x1400f2350: mov r11b, byte ptr [rbp - 2]
    r11 = t354;

    // 0x1400f2357: or rcx, qword ptr [rbp - 0xb0]
    rcx = t355;

    // 0x1400f235e: mov r9, qword ptr [rbp - 0xe8]
    r9 = v7232;

    // 0x1400f2365: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11304;

    // 0x1400f236c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11135;

    // 0x1400f2374: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11256;

    // 0x1400f2383: setne cl
    rcx = t356;

    // 0x1400f2386: or cl, r11b
    rcx = t357;

    // 0x1400f2389: and cl, al
    rcx = t358;

    // 0x1400f238b: movzx eax, cl
    rax = t359;

    // 0x1400f238e: or rax, rbx
    rax = v11734;

    // 0x1400f2391: mov r10, qword ptr [rbp - 0x90]
    r10 = v9413;

    // 0x1400f2398: mov rcx, r10
    rcx = v11743;

    // 0x1400f239b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8931;

    // 0x1400f23a2: sub rcx, rdx
    rcx = t360;

    // 0x1400f23a5: imul rcx, rax
    rcx = t361;

    // 0x1400f23a9: add rcx, rdx
    rcx = t362;

    // 0x1400f23b3: mov rax, qword ptr [rbp - 0xf8]
    rax = v8058;

    // 0x1400f23ba: or rax, r8
    rax = v11641;

    // 0x1400f23bd: or rax, rdi
    rax = v11589;

    // 0x1400f23c0: or rax, r12
    rax = v11593;

    // 0x1400f23c3: or rax, rbx
    rax = v11796;

    // 0x1400f23c6: or rax, qword ptr [rbp - 0x10]
    rax = v11803;

    // 0x1400f23ca: sub rsi, r13
    rsi = t363;

    // 0x1400f23cd: imul rax, rsi
    rax = t364;

    // 0x1400f23d1: add rax, r13
    rax = t365;

    // 0x1400f23db: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8569;

    // 0x1400f23e2: mov rax, qword ptr [rbp - 0x20]
    rax = v10638;

    // 0x1400f23e6: sub rcx, rax
    rcx = v11848;

    // 0x1400f23e9: imul r14, rcx
    r14 = t366;

    // 0x1400f23ed: mov rdx, r10
    rdx = v11743;

    // 0x1400f23f0: sub rdx, rax
    rdx = v11864;

    // 0x1400f23f3: sub rdx, r14
    rdx = t367;

    // 0x1400f23fb: add rax, r14
    rax = v11860;

    // 0x1400f23fe: sub rcx, r14
    rcx = t368;

    // 0x1400f2401: add rax, rdx
    rax = v11886;

    // 0x1400f2404: sub rcx, rdx
    rcx = v11894;

    // 0x1400f240c: add rcx, rax
    rcx = v11902;

    // 0x1400f2424: add rax, qword ptr [rbp - 0xb8]
    rax = t369;

    // 0x1400f2443: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9453;

    // 0x1400f2458: add rax, rsi
    rax = v11986;

    // 0x1400f245b: imul rax, qword ptr [rbp - 0x40]
    rax = v11988;

    // 0x1400f2466: imul r15, r12
    r15 = t370;

    // 0x1400f246a: sub rsi, r15
    rsi = t371;

    // 0x1400f2477: add rcx, rsi
    rcx = t372;

    // 0x1400f248d: sub rsi, rcx
    rsi = v12020;

    // 0x1400f2490: add rsi, rdx
    rsi = t373;

    // 0x1400f2497: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8156;

    // 0x1400f249e: mov r8, qword ptr [rbp - 0x18]
    r8 = v11323;

    // 0x1400f24a2: add rdx, r8
    rdx = t374;

    // 0x1400f24a5: add rdx, 0xec653
    rdx = t375;

    // 0x1400f24ac: add rax, rdi
    rax = v11996;

    // 0x1400f24af: add rax, r15
    rax = t376;

    // 0x1400f24b2: add rax, rcx
    rax = v12096;

    // 0x1400f24b5: add rax, rsi
    rax = v12104;

    // 0x1400f24c2: add rcx, rax
    rcx = t377;

    // 0x1400f24c5: add rcx, rdx
    rcx = t378;

    // 0x1400f24c8: mov r12, r9
    r12 = v11664;

    // 0x1400f24d2: pop rbp
    rbp = v8003;

    // 0x140483c8f: mov rsp, r12
    rsp = v12138;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11679;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11692;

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
    r9 = v11620;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11761;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7655;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11829;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11922;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12172;

    // 0x14014ff7b: mov rax, rcx
    rax = v12166;

    // 0x14014ff88: mov r10, rsi
    r10 = v12300;

    // 0x14014ff8b: imul r10, r8
    r10 = t379;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12308;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t380;

    // 0x14014ff96: mov rcx, r10
    rcx = v12308;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t381;

    // 0x14014ff9d: shr rbx, cl
    rbx = t382;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12222;

    // 0x14014ffa3: xor rbx, r10
    rbx = t383;

    // 0x14014ffa6: imul rbx, r8
    rbx = t384;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t385;

    // 0x14014ffad: shl rax, 0x30
    rax = t386;

    // 0x14014ffb1: or rax, r9
    rax = t387;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t388;

    // 0x14014ffc9: neg rcx
    rcx = t389;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t390;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t391;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t392;

    // 0x14014fff8: imul rdx, rbx
    rdx = t393;

    // 0x140150003: sub r9, rdx
    r9 = t394;

    // 0x140150006: mov rdx, rax
    rdx = v12364;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t395;
    *(uint8_t*)0x7fff001fee4e = t396;
    *(uint8_t*)0x7fff001fee4d = t397;
    *(uint8_t*)0x7fff001fee4c = t398;
    *(uint8_t*)0x7fff001fee4b = t399;
    *(uint8_t*)0x7fff001fee4a = t400;
    *(uint8_t*)0x7fff001fee49 = t401;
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
    *(uint8_t*)0x7fff001fee77 = t402;
    *(uint8_t*)0x7fff001fee76 = t403;
    *(uint8_t*)0x7fff001fee75 = t404;
    *(uint8_t*)0x7fff001fee74 = t405;
    *(uint8_t*)0x7fff001fee73 = t406;
    *(uint8_t*)0x7fff001fee72 = t407;
    *(uint8_t*)0x7fff001fee71 = t408;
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
    *(uint8_t*)0x7fff001fee97 = t409;
    *(uint8_t*)0x7fff001fee96 = t410;
    *(uint8_t*)0x7fff001fee95 = t411;
    *(uint8_t*)0x7fff001fee94 = t412;
    *(uint8_t*)0x7fff001fee93 = t413;
    *(uint8_t*)0x7fff001fee92 = t414;
    *(uint8_t*)0x7fff001fee91 = t415;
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
    *(uint8_t*)0x7fff001feecf = t416;
    *(uint8_t*)0x7fff001feece = t417;
    *(uint8_t*)0x7fff001feecd = t418;
    *(uint8_t*)0x7fff001feecc = t419;
    *(uint8_t*)0x7fff001feecb = t420;
    *(uint8_t*)0x7fff001feeca = t421;
    *(uint8_t*)0x7fff001feec9 = t422;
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
    *(uint8_t*)0x7fff001fee27 = t423;
    *(uint8_t*)0x7fff001fee26 = t424;
    *(uint8_t*)0x7fff001fee25 = t425;
    *(uint8_t*)0x7fff001fee24 = t426;
    *(uint8_t*)0x7fff001fee23 = t427;
    *(uint8_t*)0x7fff001fee22 = t428;
    *(uint8_t*)0x7fff001fee21 = t429;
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
    *(uint8_t*)0x7fff001fef2f = t430;
    *(uint8_t*)0x7fff001fef2e = t431;
    *(uint8_t*)0x7fff001fef2d = t432;
    *(uint8_t*)0x7fff001fef2c = t433;
    *(uint8_t*)0x7fff001fef2b = t434;
    *(uint8_t*)0x7fff001fef2a = t435;
    *(uint8_t*)0x7fff001fef29 = t436;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t437;
    *(uint8_t*)0x7fff001fef3e = t438;
    *(uint8_t*)0x7fff001fef3d = t439;
    *(uint8_t*)0x7fff001fef3c = t440;
    *(uint8_t*)0x7fff001fef3b = t441;
    *(uint8_t*)0x7fff001fef3a = t442;
    *(uint8_t*)0x7fff001fef39 = t443;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t444;
    *(uint8_t*)0x7fff001fef46 = t445;
    *(uint8_t*)0x7fff001fef45 = t446;
    *(uint8_t*)0x7fff001fef44 = t447;
    *(uint8_t*)0x7fff001fef43 = t448;
    *(uint8_t*)0x7fff001fef42 = t449;
    *(uint8_t*)0x7fff001fef41 = t450;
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
    *(uint8_t*)0x7fff001fef67 = t451;
    *(uint8_t*)0x7fff001fef66 = t452;
    *(uint8_t*)0x7fff001fef65 = t453;
    *(uint8_t*)0x7fff001fef64 = t454;
    *(uint8_t*)0x7fff001fef63 = t455;
    *(uint8_t*)0x7fff001fef62 = t456;
    *(uint8_t*)0x7fff001fef61 = t457;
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
    *(uint8_t*)0x7fff001fef97 = t458;
    *(uint8_t*)0x7fff001fef96 = t459;
    *(uint8_t*)0x7fff001fef95 = t460;
    *(uint8_t*)0x7fff001fef94 = t461;
    *(uint8_t*)0x7fff001fef93 = t462;
    *(uint8_t*)0x7fff001fef92 = t463;
    *(uint8_t*)0x7fff001fef91 = t464;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t465;
    *(uint8_t*)0x7fff001fef9e = t466;
    *(uint8_t*)0x7fff001fef9d = t467;
    *(uint8_t*)0x7fff001fef9c = t468;
    *(uint8_t*)0x7fff001fef9b = t469;
    *(uint8_t*)0x7fff001fef9a = t470;
    *(uint8_t*)0x7fff001fef99 = t471;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t472;
    *(uint8_t*)0x7fff001fefb6 = t473;
    *(uint8_t*)0x7fff001fefb5 = t474;
    *(uint8_t*)0x7fff001fefb4 = t475;
    *(uint8_t*)0x7fff001fefb3 = t476;
    *(uint8_t*)0x7fff001fefb2 = t477;
    *(uint8_t*)0x7fff001fefb1 = t478;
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

    // 0x140430cf1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420a8b52: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420a8b60: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1420a8b75: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141755693: push rbp
    *(uint8_t*)0x7fff001fee37 = t451;
    *(uint8_t*)0x7fff001fee36 = t452;
    *(uint8_t*)0x7fff001fee35 = t453;
    *(uint8_t*)0x7fff001fee34 = t454;
    *(uint8_t*)0x7fff001fee33 = t455;
    *(uint8_t*)0x7fff001fee32 = t456;
    *(uint8_t*)0x7fff001fee31 = t457;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417556ae: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x14175575f: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2910;

    // 0x141755785: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2966;

    // 0x1417557d7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417557fb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf4fcc72ba955f535;

    // 0x141755801: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3186;

    // 0x141755814: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf4fcc72ba955f536;

    // 0x14175582a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3badecb9374b180e;

    // 0x141755831: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3237;

    // 0x141755841: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3badecb9374b180d;

    // 0x141755847: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3267;

    // 0x141755864: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x141755877: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3218;

    // 0x141755882: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3361;

    // 0x1417558a6: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3167;

    // 0x1417558be: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3458;

    // 0x1417558cf: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v2820;

    // 0x141755941: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xed;
    *(uint64_t*)0x7fff001fed28 = v3624;

    // 0x141755954: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xc7eca10648cc27be;

    // 0x14175595b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3660;

    // 0x141755982: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3708;

    // 0x1417559a0: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t479;
    *(uint8_t*)0x7fff001fee2e = t480;
    *(uint8_t*)0x7fff001fee2d = t481;
    *(uint8_t*)0x7fff001fee2c = t482;
    *(uint8_t*)0x7fff001fee2b = t483;
    *(uint8_t*)0x7fff001fee2a = t484;
    *(uint8_t*)0x7fff001fee29 = t485;
    *(uint64_t*)0x7fff001fee28 = v3740;

    // 0x1417559e1: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141755a2c: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3928;

    // 0x141755a39: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3945;

    // 0x141755a58: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3971;

    // 0x141755a77: cmp rdi, rsi
    *(bytes<0>*)<sym> = v3807;

    // 0x141755a89: cmp rbx, rsi
    *(bytes<0>*)<sym> = v3877;

    // 0x141755aa4: cmp r14, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v3989;

    // 0x141755aa8: adc r8d, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x141755abb: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141755ac8: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t487;
    *(uint8_t*)0x7fff001fed26 = t488;
    *(uint8_t*)0x7fff001fed25 = t489;
    *(uint8_t*)0x7fff001fed24 = t490;
    *(uint8_t*)0x7fff001fed23 = t491;
    *(uint8_t*)0x7fff001fed22 = t492;
    *(uint8_t*)0x7fff001fed21 = t493;
    *(uint64_t*)0x7fff001fed20 = v4194;

    // 0x141755b2a: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4303;

    // 0x141755bf4: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x6b;
    *(uint8_t*)0x7fff001fed36 = 0x7e;
    *(uint8_t*)0x7fff001fed35 = 0x9d;
    *(uint8_t*)0x7fff001fed34 = 0xde;
    *(uint8_t*)0x7fff001fed33 = 0x6;
    *(uint8_t*)0x7fff001fed32 = 0x42;
    *(uint8_t*)0x7fff001fed31 = 0xed;
    *(uint64_t*)0x7fff001fed30 = v4330;

    // 0x141755c6d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xadaab6e524cb049c;

    // 0x141755c74: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2d = 0x7d;
    *(uint8_t*)0x7fff001fee2c = 0xf6;
    *(uint8_t*)0x7fff001fee2b = 0x35;
    *(uint8_t*)0x7fff001fee2a = 0xd9;
    *(uint8_t*)0x7fff001fee29 = 0x2b;
    *(uint64_t*)0x7fff001fee28 = v4683;

    // 0x141755c82: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t494;
    *(uint8_t*)0x7fff001fee0e = t495;
    *(uint8_t*)0x7fff001fee0d = t496;
    *(uint8_t*)0x7fff001fee0c = t497;
    *(uint8_t*)0x7fff001fee0b = t498;
    *(uint8_t*)0x7fff001fee0a = t499;
    *(uint8_t*)0x7fff001fee09 = t500;
    *(uint64_t*)0x7fff001fee08 = v4698;

    // 0x141755c93: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t501;
    *(uint8_t*)0x7fff001fedae = t502;
    *(uint8_t*)0x7fff001fedad = t503;
    *(uint8_t*)0x7fff001fedac = t504;
    *(uint8_t*)0x7fff001fedab = t505;
    *(uint8_t*)0x7fff001fedaa = t506;
    *(uint8_t*)0x7fff001feda9 = t507;
    *(uint64_t*)0x7fff001feda8 = v4713;

    // 0x141755ca2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t508;
    *(uint8_t*)0x7fff001fed4e = t509;
    *(uint8_t*)0x7fff001fed4d = t510;
    *(uint8_t*)0x7fff001fed4c = t511;
    *(uint8_t*)0x7fff001fed4b = t512;
    *(uint8_t*)0x7fff001fed4a = t513;
    *(uint8_t*)0x7fff001fed49 = t514;
    *(uint64_t*)0x7fff001fed48 = v4726;

    // 0x141755cb1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t515;
    *(uint8_t*)0x7fff001fed46 = t516;
    *(uint8_t*)0x7fff001fed45 = t517;
    *(uint8_t*)0x7fff001fed44 = t518;
    *(uint8_t*)0x7fff001fed43 = t519;
    *(uint8_t*)0x7fff001fed42 = t520;
    *(uint8_t*)0x7fff001fed41 = t521;
    *(uint64_t*)0x7fff001fed40 = v4739;

    // 0x141755cc0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t522;
    *(uint8_t*)0x7fff001fed96 = t523;
    *(uint8_t*)0x7fff001fed95 = t524;
    *(uint8_t*)0x7fff001fed94 = t525;
    *(uint8_t*)0x7fff001fed93 = t526;
    *(uint8_t*)0x7fff001fed92 = t527;
    *(uint8_t*)0x7fff001fed91 = t528;
    *(uint64_t*)0x7fff001fed90 = v4752;

    // 0x141755ccf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t529;
    *(uint8_t*)0x7fff001fedfe = t530;
    *(uint8_t*)0x7fff001fedfd = t531;
    *(uint8_t*)0x7fff001fedfc = t532;
    *(uint8_t*)0x7fff001fedfb = t533;
    *(uint8_t*)0x7fff001fedfa = t534;
    *(uint8_t*)0x7fff001fedf9 = t535;
    *(uint64_t*)0x7fff001fedf8 = v4765;

    // 0x141755cdb: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t536;
    *(uint8_t*)0x7fff001fed3e = t537;
    *(uint8_t*)0x7fff001fed3d = t538;
    *(uint8_t*)0x7fff001fed3c = t539;
    *(uint8_t*)0x7fff001fed3b = t540;
    *(uint8_t*)0x7fff001fed3a = t541;
    *(uint8_t*)0x7fff001fed39 = t542;
    *(uint64_t*)0x7fff001fed38 = v4778;

    // 0x141755cf4: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4795;

    // 0x141755d89: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4956;

    // 0x141755d9a: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v4880;

    // 0x141755dd0: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5040;

    // 0x141755e10: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5120;

    // 0x141755e29: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5163;

    // 0x141755e60: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5227;

    // 0x141755e6f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5256;

    // 0x141755f8d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5591;

    // 0x141755fd6: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5679;

    // 0x141755fe4: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t543;
    *(uint8_t*)0x7fff001fedc6 = t544;
    *(uint8_t*)0x7fff001fedc5 = t545;
    *(uint8_t*)0x7fff001fedc4 = t546;
    *(uint8_t*)0x7fff001fedc3 = t547;
    *(uint8_t*)0x7fff001fedc2 = t548;
    *(uint8_t*)0x7fff001fedc1 = t549;
    *(uint64_t*)0x7fff001fedc0 = v5710;

    // 0x141756150: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v6129;

    // 0x141756191: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v6223;

    // 0x1417561d8: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v6300;

    // 0x141756235: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v6054;

    // 0x141756246: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v6211;

    // 0x141756254: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t550;
    *(uint8_t*)0x7fff001fedae = t551;
    *(uint8_t*)0x7fff001fedad = t552;
    *(uint8_t*)0x7fff001fedac = t553;
    *(uint8_t*)0x7fff001fedab = t554;
    *(uint8_t*)0x7fff001fedaa = t555;
    *(uint8_t*)0x7fff001feda9 = t556;
    *(uint64_t*)0x7fff001feda8 = v6505;

    // 0x141756275: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6559;

    // 0x1417562a1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t557;
    *(uint8_t*)0x7fff001fee0e = t558;
    *(uint8_t*)0x7fff001fee0d = t559;
    *(uint8_t*)0x7fff001fee0c = t560;
    *(uint8_t*)0x7fff001fee0b = t561;
    *(uint8_t*)0x7fff001fee0a = t562;
    *(uint8_t*)0x7fff001fee09 = t563;
    *(uint64_t*)0x7fff001fee08 = v6641;

    // 0x1417562b2: or eax, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x1417562b5: lea r13d, [r11 + r15]
    *(bytes<0>*)<sym> = t564;

    // 0x1417562c5: mov eax, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x1417562c8: and eax, r8d
    *(bytes<0>*)<sym> = t565;

    // 0x1417562cb: and esi, r8d
    *(bytes<0>*)<sym> = t566;

    // 0x1417562df: mov edx, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x1417562e2: and edx, r8d
    *(bytes<0>*)<sym> = t568;

    // 0x1417562e5: lea r9d, [rcx + r10]
    *(bytes<0>*)<sym> = t567;

    // 0x1417562e9: or r10d, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x1417562ef: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417562f7: cmp r13d, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1417562fd: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = t570;

    // 0x141756309: sub r9d, eax
    *(bytes<0>*)<sym> = t571;

    // 0x141756316: and esi, r8d
    *(bytes<0>*)<sym> = t572;

    // 0x141756319: and edi, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x141756320: mov eax, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x141756323: and eax, r8d
    *(bytes<0>*)<sym> = t575;

    // 0x141756326: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t576;
    *(uint8_t*)0x7fff001fedd2 = t577;
    *(uint8_t*)0x7fff001fedd1 = t578;
    *(uint32_t*)0x7fff001fedd0 = v6865;

    // 0x14175632d: lea eax, [r14 + r15]
    *(bytes<0>*)<sym> = t574;

    // 0x141756331: or r15d, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x141756336: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14175633b: mov dword ptr [rbp - 0x8c], r11d
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x141756347: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14175635a: cmp edi, esi
    *(bytes<0>*)<sym> = t579;

    // 0x141756372: mov qword ptr [rdi + rsi], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v6983;

    // 0x141756376: mov edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t570;

    // 0x141756379: add r10d, edi
    *(bytes<0>*)<sym> = t580;

    // 0x14175637c: neg r10d
    *(bytes<0>*)<sym> = t581;

    // 0x141756381: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t582;

    // 0x141756399: mov r13d, esi
    *(bytes<0>*)<sym> = t583;

    // 0x14175639c: and r13d, edi
    *(bytes<0>*)<sym> = t584;

    // 0x14175639f: or r13d, r11d
    *(bytes<0>*)<sym> = t585;

    // 0x1417563a6: and edi, r8d
    *(bytes<0>*)<sym> = t586;

    // 0x1417563ac: sub eax, r13d
    *(bytes<0>*)<sym> = t587;

    // 0x1417563af: and r8d, eax
    *(bytes<0>*)<sym> = t588;

    // 0x1417563cf: mov eax, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x1417563de: cmp dword ptr [rbp - 0x60], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417563f0: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141756401: cmp r8d, edi
    *(bytes<0>*)<sym> = t590;

    // 0x14175640f: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fee40 = v7234;

    // 0x14175641a: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v7247;

    // 0x141756423: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t598;
    *(uint8_t*)0x7fff001fee76 = t599;
    *(uint8_t*)0x7fff001fee75 = t600;
    *(uint8_t*)0x7fff001fee74 = t601;
    *(uint8_t*)0x7fff001fee73 = t602;
    *(uint8_t*)0x7fff001fee72 = t603;
    *(uint8_t*)0x7fff001fee71 = t604;
    *(uint64_t*)0x7fff001fee70 = v7260;

    // 0x141756432: add r13d, r15d
    *(bytes<0>*)<sym> = t605;

    // 0x141756435: neg r13d
    *(bytes<0>*)<sym> = t606;

    // 0x141756438: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t607;

    // 0x141756449: movzx eax, dl
    *(bytes<0>*)<sym> = t608;
    *(bytes<0>*)<sym> = t609;

    // 0x141756466: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7364;

    // 0x14175651e: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t610;
    *(uint8_t*)0x7fff001fef2e = t611;
    *(uint8_t*)0x7fff001fef2d = t612;
    *(uint8_t*)0x7fff001fef2c = t613;
    *(uint8_t*)0x7fff001fef2b = t614;
    *(uint8_t*)0x7fff001fef2a = t615;
    *(uint8_t*)0x7fff001fef29 = t616;
    *(uint64_t*)0x7fff001fef28 = v7535;

    // 0x141756561: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t617;
    *(uint8_t*)0x7fff001fef36 = t618;
    *(uint8_t*)0x7fff001fef35 = t619;
    *(uint8_t*)0x7fff001fef34 = t620;
    *(uint8_t*)0x7fff001fef33 = t621;
    *(uint8_t*)0x7fff001fef32 = t622;
    *(uint8_t*)0x7fff001fef31 = t623;
    *(uint64_t*)0x7fff001fef30 = v7613;

    // 0x141756584: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t624;
    *(uint8_t*)0x7fff001fef46 = t625;
    *(uint8_t*)0x7fff001fef45 = t626;
    *(uint8_t*)0x7fff001fef44 = t627;
    *(uint8_t*)0x7fff001fef43 = t628;
    *(uint8_t*)0x7fff001fef42 = t629;
    *(uint8_t*)0x7fff001fef41 = t630;
    *(uint64_t*)0x7fff001fef40 = v7655;

    // 0x1417565d2: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t631;
    *(uint8_t*)0x7fff001fefb6 = t632;
    *(uint8_t*)0x7fff001fefb5 = t633;
    *(uint8_t*)0x7fff001fefb4 = t634;
    *(uint8_t*)0x7fff001fefb3 = t635;
    *(uint8_t*)0x7fff001fefb2 = t636;
    *(uint8_t*)0x7fff001fefb1 = t637;
    *(uint64_t*)0x7fff001fefb0 = v7762;

    // 0x14175660d: mov qword ptr [r12 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v7831;

    // 0x141756627: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t638;
    *(uint8_t*)0x7fff001fefe6 = t639;
    *(uint8_t*)0x7fff001fefe5 = t640;
    *(uint8_t*)0x7fff001fefe4 = t641;
    *(uint8_t*)0x7fff001fefe3 = t642;
    *(uint8_t*)0x7fff001fefe2 = t643;
    *(uint8_t*)0x7fff001fefe1 = t644;
    *(uint64_t*)0x7fff001fefe0 = v7860;

    // 0x1400f17ae: push rbp
    *(uint8_t*)0x7fff001fee37 = t645;
    *(uint8_t*)0x7fff001fee36 = t646;
    *(uint8_t*)0x7fff001fee35 = t647;
    *(uint8_t*)0x7fff001fee34 = t648;
    *(uint8_t*)0x7fff001fee33 = t649;
    *(uint8_t*)0x7fff001fee32 = t650;
    *(uint8_t*)0x7fff001fee31 = t651;
    *(uint64_t*)0x7fff001fee30 = v8003;

    // 0x1400f17da: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf8ce4241bcbdad1;

    // 0x1400f17e0: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8058;

    // 0x1400f17f4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf8ce4241bcbdad2;

    // 0x1400f1826: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf32d8f76266dd56f;

    // 0x1400f1829: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1400f1839: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xf32d8f76266dd570;

    // 0x1400f18fc: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v8156;

    // 0x1400f1909: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v8379;

    // 0x1400f1931: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8154;

    // 0x1400f1944: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x904eb0e2de1fcd98;

    // 0x1400f194e: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v7232;

    // 0x1400f1959: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xbf;
    *(uint8_t*)0x7fff001fedbe = 0xb;
    *(uint8_t*)0x7fff001fedbd = 0x8d;
    *(uint8_t*)0x7fff001fedbc = 0xae;
    *(uint8_t*)0x7fff001fedbb = 0xbf;
    *(uint8_t*)0x7fff001fedba = 0x20;
    *(uint8_t*)0x7fff001fedb9 = 0x99;
    *(uint64_t*)0x7fff001fedb8 = v8476;

    // 0x1400f1962: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t652;
    *(uint8_t*)0x7fff001fedee = t653;
    *(uint8_t*)0x7fff001feded = t654;
    *(uint8_t*)0x7fff001fedec = t655;
    *(uint8_t*)0x7fff001fedeb = t656;
    *(uint8_t*)0x7fff001fedea = t657;
    *(uint8_t*)0x7fff001fede9 = t658;
    *(uint64_t*)0x7fff001fede8 = v8489;

    // 0x1400f196b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t659;
    *(uint8_t*)0x7fff001fede6 = t660;
    *(uint8_t*)0x7fff001fede5 = t661;
    *(uint8_t*)0x7fff001fede4 = t662;
    *(uint8_t*)0x7fff001fede3 = t663;
    *(uint8_t*)0x7fff001fede2 = t664;
    *(uint8_t*)0x7fff001fede1 = t665;
    *(uint64_t*)0x7fff001fede0 = v8502;

    // 0x1400f1977: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t666;
    *(uint8_t*)0x7fff001fedfe = t667;
    *(uint8_t*)0x7fff001fedfd = t668;
    *(uint8_t*)0x7fff001fedfc = t669;
    *(uint8_t*)0x7fff001fedfb = t670;
    *(uint8_t*)0x7fff001fedfa = t671;
    *(uint8_t*)0x7fff001fedf9 = t672;
    *(uint64_t*)0x7fff001fedf8 = v8515;

    // 0x1400f1983: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t673;
    *(uint8_t*)0x7fff001fed5e = t674;
    *(uint8_t*)0x7fff001fed5d = t675;
    *(uint8_t*)0x7fff001fed5c = t676;
    *(uint8_t*)0x7fff001fed5b = t677;
    *(uint8_t*)0x7fff001fed5a = t678;
    *(uint8_t*)0x7fff001fed59 = t679;
    *(uint64_t*)0x7fff001fed58 = v8528;

    // 0x1400f199a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t680;
    *(uint8_t*)0x7fff001fed66 = t681;
    *(uint8_t*)0x7fff001fed65 = t682;
    *(uint8_t*)0x7fff001fed64 = t683;
    *(uint8_t*)0x7fff001fed63 = t684;
    *(uint8_t*)0x7fff001fed62 = t685;
    *(uint8_t*)0x7fff001fed61 = t686;
    *(uint64_t*)0x7fff001fed60 = v8543;

    // 0x1400f19a9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t687;
    *(uint8_t*)0x7fff001fee1e = t688;
    *(uint8_t*)0x7fff001fee1d = t689;
    *(uint8_t*)0x7fff001fee1c = t690;
    *(uint8_t*)0x7fff001fee1b = t691;
    *(uint8_t*)0x7fff001fee1a = t692;
    *(uint8_t*)0x7fff001fee19 = t693;
    *(uint64_t*)0x7fff001fee18 = v8556;

    // 0x1400f19b5: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t694;
    *(uint8_t*)0x7fff001fed46 = t695;
    *(uint8_t*)0x7fff001fed45 = t696;
    *(uint8_t*)0x7fff001fed44 = t697;
    *(uint8_t*)0x7fff001fed43 = t698;
    *(uint8_t*)0x7fff001fed42 = t699;
    *(uint8_t*)0x7fff001fed41 = t700;
    *(uint64_t*)0x7fff001fed40 = v8569;

    // 0x1400f19ca: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8584;

    // 0x1400f19f8: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8463;

    // 0x1400f1a02: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v8657;

    // 0x1400f1a4d: imul edi, ecx, 0x181
    *(bytes<0>*)<sym> = t701;

    // 0x1400f1a53: add edi, edx
    *(bytes<0>*)<sym> = t702;

    // 0x1400f1a79: adc edx, edi
    *(bytes<0>*)<sym> = t703;

    // 0x1400f1aa6: shl edx, 0x1a
    *(bytes<0>*)<sym> = t704;

    // 0x1400f1aa9: or edx, esi
    *(bytes<0>*)<sym> = t705;

    // 0x1400f1ab8: and eax, 0x1a39f73
    *(bytes<0>*)<sym> = t706;

    // 0x1400f1abd: cmp rdi, rsi
    *(bytes<0>*)<sym> = t707;

    // 0x1400f1ac0: adc edx, 0
    *(bytes<0>*)<sym> = t708;

    // 0x1400f1ac6: cmp rdi, r15
    *(bytes<0>*)<sym> = t709;

    // 0x1400f1ac9: sbb edx, eax
    *(bytes<0>*)<sym> = t710;

    // 0x1400f1acb: add edx, 0x2d1cfb9
    *(bytes<0>*)<sym> = t711;

    // 0x1400f1ad8: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t712;
    *(uint8_t*)0x7fff001fed6e = t713;
    *(uint8_t*)0x7fff001fed6d = t714;
    *(uint8_t*)0x7fff001fed6c = t715;
    *(uint8_t*)0x7fff001fed6b = t716;
    *(uint8_t*)0x7fff001fed6a = t717;
    *(uint8_t*)0x7fff001fed69 = t718;
    *(uint64_t*)0x7fff001fed68 = v8931;

    // 0x1400f1b34: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9040;

    // 0x1400f1c63: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1e6e6fabc9d1c5f4;

    // 0x1400f1c99: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9453;

    // 0x1400f1d2c: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x72;

    // 0x1400f1d35: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9639;

    // 0x1400f1d8e: cmp rdi, rcx
    *(bytes<0>*)<sym> = t719;

    // 0x1400f1d98: movzx esi, r10b
    *(bytes<0>*)<sym> = t720;
    *(bytes<0>*)<sym> = t721;

    // 0x1400f1dc1: and r8d, esi
    *(bytes<0>*)<sym> = t722;

    // 0x1400f1dc4: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t723;
    *(uint8_t*)0x7fff001fedd6 = t724;
    *(uint8_t*)0x7fff001fedd5 = t725;
    *(uint8_t*)0x7fff001fedd4 = t726;
    *(uint8_t*)0x7fff001fedd3 = t727;
    *(uint8_t*)0x7fff001fedd2 = t728;
    *(uint8_t*)0x7fff001fedd1 = t729;
    *(uint64_t*)0x7fff001fedd0 = v9811;

    // 0x1400f1dd2: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t730;
    *(uint8_t*)0x7fff001fed7e = t731;
    *(uint8_t*)0x7fff001fed7d = t732;
    *(uint8_t*)0x7fff001fed7c = t733;
    *(uint8_t*)0x7fff001fed7b = t734;
    *(uint8_t*)0x7fff001fed7a = t735;
    *(uint8_t*)0x7fff001fed79 = t736;
    *(uint64_t*)0x7fff001fed78 = v9840;

    // 0x1400f1e8a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t737;
    *(uint8_t*)0x7fff001fed8e = t738;
    *(uint8_t*)0x7fff001fed8d = t739;
    *(uint8_t*)0x7fff001fed8c = t740;
    *(uint8_t*)0x7fff001fed8b = t741;
    *(uint8_t*)0x7fff001fed8a = t742;
    *(uint8_t*)0x7fff001fed89 = t743;
    *(uint64_t*)0x7fff001fed88 = v10051;

    // 0x1400f1ea8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t744;
    *(uint8_t*)0x7fff001fed86 = t745;
    *(uint8_t*)0x7fff001fed85 = t746;
    *(uint8_t*)0x7fff001fed84 = t747;
    *(uint8_t*)0x7fff001fed83 = t748;
    *(uint8_t*)0x7fff001fed82 = t749;
    *(uint8_t*)0x7fff001fed81 = t750;
    *(uint64_t*)0x7fff001fed80 = v10091;

    // 0x1400f1eaf: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x42;
    *(uint8_t*)0x7fff001fedae = 0x4f;
    *(uint8_t*)0x7fff001fedad = 0x3a;
    *(uint8_t*)0x7fff001fedac = 0x94;
    *(uint8_t*)0x7fff001fedab = 0xd3;
    *(uint8_t*)0x7fff001fedaa = 0x78;
    *(uint8_t*)0x7fff001feda9 = 0x2d;
    *(uint64_t*)0x7fff001feda8 = v9622;

    // 0x1400f1ed0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10141;

    // 0x1400f1f26: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t751;
    *(uint8_t*)0x7fff001fed96 = t752;
    *(uint8_t*)0x7fff001fed95 = t753;
    *(uint8_t*)0x7fff001fed94 = t754;
    *(uint8_t*)0x7fff001fed93 = t755;
    *(uint8_t*)0x7fff001fed92 = t756;
    *(uint8_t*)0x7fff001fed91 = t757;
    *(uint64_t*)0x7fff001fed90 = v10245;

    // 0x1400f1f5f: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10309;

    // 0x1400f1f70: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10158;

    // 0x1400f2053: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10610;

    // 0x1400f2070: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10638;

    // 0x1400f2085: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t758;
    *(uint8_t*)0x7fff001feda6 = t759;
    *(uint8_t*)0x7fff001feda5 = t760;
    *(uint8_t*)0x7fff001feda4 = t761;
    *(uint8_t*)0x7fff001feda3 = t762;
    *(uint8_t*)0x7fff001feda2 = t763;
    *(uint8_t*)0x7fff001feda1 = t764;
    *(uint64_t*)0x7fff001feda0 = v9413;

    // 0x1400f20b6: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10708;

    // 0x1400f20d1: cmp r13, rax
    *(bytes<0>*)<sym> = t765;

    // 0x1400f21b3: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11015;

    // 0x1400f21ef: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t766;
    *(uint8_t*)0x7fff001fedee = t767;
    *(uint8_t*)0x7fff001feded = t768;
    *(uint8_t*)0x7fff001fedec = t769;
    *(uint8_t*)0x7fff001fedeb = t770;
    *(uint8_t*)0x7fff001fedea = t771;
    *(uint8_t*)0x7fff001fede9 = t772;
    *(uint64_t*)0x7fff001fede8 = v11135;

    // 0x1400f2239: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11129;

    // 0x1400f2240: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t773;
    *(uint8_t*)0x7fff001fede6 = t774;
    *(uint8_t*)0x7fff001fede5 = t775;
    *(uint8_t*)0x7fff001fede4 = t776;
    *(uint8_t*)0x7fff001fede3 = t777;
    *(uint8_t*)0x7fff001fede2 = t778;
    *(uint8_t*)0x7fff001fede1 = t779;
    *(uint64_t*)0x7fff001fede0 = v11256;

    // 0x1400f2272: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t780;
    *(uint8_t*)0x7fff001fedfe = t781;
    *(uint8_t*)0x7fff001fedfd = t782;
    *(uint8_t*)0x7fff001fedfc = t783;
    *(uint8_t*)0x7fff001fedfb = t784;
    *(uint8_t*)0x7fff001fedfa = t785;
    *(uint8_t*)0x7fff001fedf9 = t786;
    *(uint64_t*)0x7fff001fedf8 = v11304;

    // 0x1400f2279: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t787;
    *(uint8_t*)0x7fff001fee1e = t788;
    *(uint8_t*)0x7fff001fee1d = t789;
    *(uint8_t*)0x7fff001fee1c = t790;
    *(uint8_t*)0x7fff001fee1b = t791;
    *(uint8_t*)0x7fff001fee1a = t792;
    *(uint8_t*)0x7fff001fee19 = t793;
    *(uint64_t*)0x7fff001fee18 = v11323;

    // 0x1400f22a1: or ecx, eax
    *(bytes<0>*)<sym> = t794;

    // 0x1400f22a3: cmp r13, r11
    *(bytes<0>*)<sym> = t795;

    // 0x1400f22a6: adc r9d, eax
    *(bytes<0>*)<sym> = t796;

    // 0x1400f22ac: cmp r13, r8
    *(bytes<0>*)<sym> = t797;

    // 0x1400f22af: sbb r9d, ecx
    *(bytes<0>*)<sym> = t798;

    // 0x1400f22da: or r11d, r8d
    *(bytes<0>*)<sym> = t799;

    // 0x1400f22dd: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400f22e0: adc edi, r8d
    *(bytes<0>*)<sym> = t799;

    // 0x1400f22e6: cmp rbx, rdx
    *(bytes<0>*)<sym> = t800;

    // 0x1400f22e9: sbb edi, r11d
    *(bytes<0>*)<sym> = t801;

    // 0x1400f2369: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t802;
    *(uint8_t*)0x7fff001fee46 = t803;
    *(uint8_t*)0x7fff001fee45 = t804;
    *(uint8_t*)0x7fff001fee44 = t805;
    *(uint8_t*)0x7fff001fee43 = t806;
    *(uint8_t*)0x7fff001fee42 = t807;
    *(uint8_t*)0x7fff001fee41 = t808;
    *(uint64_t*)0x7fff001fee40 = v11666;

    // 0x1400f2370: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t809;
    *(uint8_t*)0x7fff001fee4e = t810;
    *(uint8_t*)0x7fff001fee4d = t811;
    *(uint8_t*)0x7fff001fee4c = t812;
    *(uint8_t*)0x7fff001fee4b = t813;
    *(uint8_t*)0x7fff001fee4a = t814;
    *(uint8_t*)0x7fff001fee49 = t815;
    *(uint64_t*)0x7fff001fee48 = v11679;

    // 0x1400f2378: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t816;
    *(uint8_t*)0x7fff001fee76 = t817;
    *(uint8_t*)0x7fff001fee75 = t818;
    *(uint8_t*)0x7fff001fee74 = t819;
    *(uint8_t*)0x7fff001fee73 = t820;
    *(uint8_t*)0x7fff001fee72 = t821;
    *(uint8_t*)0x7fff001fee71 = t822;
    *(uint64_t*)0x7fff001fee70 = v11692;

    // 0x1400f237c: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t823;
    *(uint8_t*)0x7fff001fef2e = t824;
    *(uint8_t*)0x7fff001fef2d = t825;
    *(uint8_t*)0x7fff001fef2c = t826;
    *(uint8_t*)0x7fff001fef2b = t827;
    *(uint8_t*)0x7fff001fef2a = t828;
    *(uint8_t*)0x7fff001fef29 = t829;
    *(uint64_t*)0x7fff001fef28 = v11620;

    // 0x1400f238b: movzx eax, cl
    *(bytes<0>*)<sym> = t830;
    *(bytes<0>*)<sym> = t831;

    // 0x1400f23ac: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t832;
    *(uint8_t*)0x7fff001fef36 = t833;
    *(uint8_t*)0x7fff001fef35 = t834;
    *(uint8_t*)0x7fff001fef34 = t835;
    *(uint8_t*)0x7fff001fef33 = t836;
    *(uint8_t*)0x7fff001fef32 = t837;
    *(uint8_t*)0x7fff001fef31 = t838;
    *(uint64_t*)0x7fff001fef30 = v11761;

    // 0x1400f23d4: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t839;
    *(uint8_t*)0x7fff001fef96 = t840;
    *(uint8_t*)0x7fff001fef95 = t841;
    *(uint8_t*)0x7fff001fef94 = t842;
    *(uint8_t*)0x7fff001fef93 = t843;
    *(uint8_t*)0x7fff001fef92 = t844;
    *(uint8_t*)0x7fff001fef91 = t845;
    *(uint64_t*)0x7fff001fef90 = v11829;

    // 0x1400f240f: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t846;
    *(uint8_t*)0x7fff001fefb6 = t847;
    *(uint8_t*)0x7fff001fefb5 = t848;
    *(uint8_t*)0x7fff001fefb4 = t849;
    *(uint8_t*)0x7fff001fefb3 = t850;
    *(uint8_t*)0x7fff001fefb2 = t851;
    *(uint8_t*)0x7fff001fefb1 = t852;
    *(uint64_t*)0x7fff001fefb0 = v11922;

    // 0x1400f242b: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t853;
    *(uint8_t*)0x7fff001fefde = t854;
    *(uint8_t*)0x7fff001fefdd = t855;
    *(uint8_t*)0x7fff001fefdc = t856;
    *(uint8_t*)0x7fff001fefdb = t857;
    *(uint8_t*)0x7fff001fefda = t858;
    *(uint8_t*)0x7fff001fefd9 = t859;
    *(uint64_t*)0x7fff001fefd8 = v11951;

    // 0x140483c92: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x140483c97;

    // 0x140483c9f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x140483ca3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t860;
    *(uint8_t*)0x7fff001feff6 = t861;
    *(uint8_t*)0x7fff001feff5 = t862;
    *(uint8_t*)0x7fff001feff4 = t863;
    *(uint8_t*)0x7fff001feff3 = t864;
    *(uint8_t*)0x7fff001feff2 = t865;
    *(uint8_t*)0x7fff001feff1 = t866;
    *(uint64_t*)0x7fff001feff0 = v12178;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t867;
    *(uint8_t*)0x7fff001fefee = t868;
    *(uint8_t*)0x7fff001fefed = t869;
    *(uint8_t*)0x7fff001fefec = t870;
    *(uint8_t*)0x7fff001fefeb = t871;
    *(uint8_t*)0x7fff001fefea = t872;
    *(uint8_t*)0x7fff001fefe9 = t873;
    *(uint64_t*)0x7fff001fefe8 = v12186;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t874;
    *(uint8_t*)0x7fff001fefe6 = t875;
    *(uint8_t*)0x7fff001fefe5 = t876;
    *(uint8_t*)0x7fff001fefe4 = t877;
    *(uint8_t*)0x7fff001fefe3 = t878;
    *(uint8_t*)0x7fff001fefe2 = t879;
    *(uint8_t*)0x7fff001fefe1 = t880;
    *(uint64_t*)0x7fff001fefe0 = v12218;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t881;
    *(uint8_t*)0x7fff001fefde = t882;
    *(uint8_t*)0x7fff001fefdd = t883;
    *(uint8_t*)0x7fff001fefdc = t884;
    *(uint8_t*)0x7fff001fefdb = t885;
    *(uint8_t*)0x7fff001fefda = t886;
    *(uint8_t*)0x7fff001fefd9 = t887;
    *(uint64_t*)0x7fff001fefd8 = v12216;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;
```
