# Devirtualized pseudocode — chain driver_14038f857

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038f857` |
| seed | `0x90ffc32c27152cdc` |
| insns_emulated | `4783` |
| expected_insns | `2299` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258b4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2147 |
| raw mem_writes | 6995 |
| stmts after lifting | 4452 |
| constant-only writes before fold | 2325 |
| constant-only writes after fold  | 2325 |
| byte-stores coalesced | 240 |
| stmts killed by DCE | 1612 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258b6
```

## CSE common sub-expressions

```
    t1 = (v3522 + v3630)
    t2 = (v3825 - v3798)
    t3 = (v3818 + v3827)
    t4 = (v3843 + v3835)
    t5 = (v3468 + v3866)
    t6 = (v3890 - v3882)
    t7 = (v3906 + v3898)
    t8 = (v3866 + v3827)
    t9 = (v3924 + v3916)
   t10 = (v3926 + v3934)
   t11 = zext<?>(v4204)
   t12 = (v4205 ^ v4196)
   t13 = (v4207 & v4177)
   t14 = (v4616 ^ v4624)
   t15 = (v4626 - v4644)
   t16 = (v4660 + v4652)
   t17 = (v4672 + v4680)
   t18 = (v4410 ^ v4624)
   t19 = (v4720 >> 0xd)
   t20 = (v4738 ^ v4734)
   t21 = (v4740 * v4734)
   t22 = (v4751 >> 0x3c)
   t23 = (v4760 >> 0x20)
   t24 = (v4762 >> (zext<64>(extract<7:0>(v4753)) & 0x3f))
   t25 = (v4778 ^ v4776)
   t26 = (v4780 * v4776)
   t27 = (v4791 >> 0x3c)
   t28 = (v4811 >> 0x20)
   t29 = (v4813 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
   t30 = (v4769 ^ v4747)
   t31 = (v4827 * v4734)
   t32 = (v4820 ^ v4787)
   t33 = (v4838 * v4776)
   t34 = (v4845 ^ v4834)
   t35 = (v4856 + v4849)
   t36 = (v4868 ^ v4866)
   t37 = (v4870 * v4866)
   t38 = (v4881 >> 0x3c)
   t39 = (v4890 >> 0x20)
   t40 = (v4892 >> (zext<64>(extract<7:0>(v4883)) & 0x3f))
   t41 = (v4899 ^ v4877)
   t42 = (v4906 * v4866)
   t43 = (v4913 ^ v4834)
   t44 = (v4924 ^ v4917)
   t45 = (v4935 ^ v4933)
   t46 = (v4937 * v4933)
   t47 = (v4948 >> 0x3c)
   t48 = (v4957 >> 0x20)
   t49 = (v4959 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
   t50 = (v4966 ^ v4944)
   t51 = (v4973 * v4933)
   t52 = (v4980 ^ v4834)
   t53 = (v4991 ^ v4984)
   t54 = (v5059 - v5044)
   t55 = (v5147 - v5145)
   t56 = (v5157 + v5145)
   t57 = (v4727 + v5214)
   t58 = (v5241 + v5247)
   t59 = (v4993 | v4926)
   t60 = concat(0x0, ((v5297 == 1) ? 0x1 : 0x0))
   t61 = (v5303 ^ v5301)
   t62 = (v5307 * v5301)
   t63 = (v5318 >> 0x3c)
   t64 = (v5327 >> 0x20)
   t65 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t66 = (v5336 ^ v5314)
   t67 = (v5343 * v5301)
   t68 = (v5350 ^ v4834)
   t69 = concat(0x0, ((v5369 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v5375)
   t71 = (v4858 * v5383)
   t72 = (v5495 - v5467)
   t73 = (v5505 + v5467)
   t74 = (v5517 - v5509)
   t75 = (v5527 + v5519)
   t76 = (v5676 + v5509)
   t77 = (v5962 - v5969)
   t78 = (v5985 + v5977)
   t79 = (v6146 - v6063)
   t80 = (v6477 - v6484)
   t81 = (v6494 + v6486)
   t82 = (v6508 ^ v6504)
   t83 = (v6510 * v6504)
   t84 = (v6521 >> 0x3c)
   t85 = (v6530 >> 0x20)
   t86 = (v6532 >> (zext<64>(extract<7:0>(v6523)) & 0x3f))
   t87 = (v6539 ^ v6517)
   t88 = (v6555 ^ v6553)
   t89 = (v6557 * v6553)
   t90 = (v6568 >> 0x3c)
   t91 = (v6577 >> 0x20)
   t92 = (v6579 >> (zext<64>(extract<7:0>(v6570)) & 0x3f))
   t93 = (v6546 * v6504)
   t94 = (v6586 ^ v6564)
   t95 = (v6597 * v6553)
   t96 = (v6604 ^ v6593)
   t97 = (v6651 + v6649)
   t98 = concat(extract<63:8>(v6564), ((v6647 == 1) ? 0x1 : 0x0))
   t99 = (v6667 ^ v6663)
  t100 = (v6669 * v6663)
  t101 = (v6680 >> 0x3c)
  t102 = (v6689 >> 0x20)
  t103 = (v6691 >> (zext<64>(extract<7:0>(v6682)) & 0x3f))
  t104 = (v4048 ^ v4624)
  t105 = (v6698 ^ v6676)
  t106 = (v6722 * v6663)
  t107 = (v6729 ^ v6593)
  t108 = concat(0x0, ((v6748 == 1) ? 0x1 : 0x0))
  t109 = (v6758 ^ v6756)
  t110 = (v6760 * v6756)
  t111 = (v6771 >> 0x3c)
  t112 = (v6780 >> 0x20)
  t113 = (v6782 >> (zext<64>(extract<7:0>(v6773)) & 0x3f))
  t114 = (v6789 ^ v6767)
  t115 = (v6813 * v6756)
  t116 = (v6820 ^ v6593)
  t117 = concat(0x0, (((v6748 == 1) ? 0x1 : 0x0) & ((v6647 == 1) ? 0x1 : 0x0)))
  t118 = concat(0x612ce8aaf742b8, ((v6846 == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, ((((v6748 == 1) ? 0x1 : 0x0) & ((v6647 == 1) ? 0x1 : 0x0)) & ((v6846 == 1) ? 0x1 : 0x0)))
  t120 = concat(extract<63:8>(v7357), 0x1)
  t121 = zext<?>(v7477)
  t122 = concat(extract<63:8>(v7478), 0x1)
  t123 = -(v6484)
  t124 = (v7519 + v7511)
  t125 = (v7529 + v3375)
  t126 = (v7557 + v7555)
  t127 = concat(extract<63:8>(v7478), (0x1 | ((((v6748 == 1) ? 0x1 : 0x0) & ((v6647 == 1) ? 0x1 : 0x0)) & ((v6846 == 1) ? 0x1 : 0x0))))
  t128 = zext<?>(v7582)
  t129 = (v7617 - v3310)
  t130 = (v7655 | v5477)
  t131 = (v7662 | v7669)
  t132 = (v7619 * v7687)
  t133 = (v7694 + v4147)
  t134 = (v7882 * v7884)
  t135 = (v7886 + v3403)
  t136 = (v7909 - v7907)
  t137 = (v7911 * v7698)
  t138 = (v7919 + v7907)
  t139 = (v7933 * v7884)
  t140 = (v8112 - v8103)
  t141 = (v8114 + v8124)
  t142 = (v8142 * v8110)
  t143 = (v8144 - v8122)
  t144 = (v8159 - v8138)
  t145 = (v8175 + v8167)
  t146 = (v8126 - v8138)
  t147 = concat(0x0, ((v6647 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (((v6647 == 1) ? 0x1 : 0x0) & ((v6846 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, ((((v6647 == 1) ? 0x1 : 0x0) & ((v6846 == 1) ? 0x1 : 0x0)) & ((v6748 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, (0x1 | ((((v6647 == 1) ? 0x1 : 0x0) & ((v6846 == 1) ? 0x1 : 0x0)) & ((v6748 == 1) ? 0x1 : 0x0))))
  t151 = zext<?>(v8472)
  t152 = (v8591 * v8595)
  t153 = (v8603 * v8601)
  t154 = (v8589 - v8597)
  t155 = (v8617 - v8579)
  t156 = (v8619 + v8605)
  t157 = (v8637 - v8597)
  t158 = (v8651 - v8647)
  t159 = (v8669 + v8667)
  t160 = (v8609 + v8593)
  t161 = (v8693 - v8597)
  t162 = (v8597 + v5247)
  t163 = (v8679 - v8647)
  t164 = (v8703 - v8647)
  t165 = (v8711 - v8647)
  t166 = (v8719 + v8647)
  t167 = (v8727 - v8761)
  t168 = (v8735 - v8761)
  t169 = (v8781 - v8761)
  t170 = (v8751 + v8761)
  t171 = (v8885 ^ v8893)
  t172 = (v8902 * v8895)
  t173 = (v8908 * v8910)
  t174 = (v8904 + v8916)
  t175 = (v8916 * v8910)
  t176 = (v8920 + v8904)
  t177 = (v8912 + v8934)
  t178 = (v8924 - v8934)
  t179 = (v8918 - v8934)
  t180 = (v9042 - v8122)
  t181 = (v9044 + v9052)
  t182 = (v9112 - v9114)
  t183 = (v9116 * v7687)
  t184 = (v9124 + v9114)
  t185 = (v9245 * v8595)
  t186 = (v9251 * v8595)
  t187 = (v9253 + v9257)
  t188 = (v9253 - v9261)
  t189 = (v9273 + v9265)
  t190 = (v9265 - v9283)
  t191 = (v9295 + v9287)
  t192 = (v9257 + v9309)
  t193 = (v9337 + v9329)
  t194 = (v9359 + v9351)
  t195 = (v9247 + v3429)
  t196 = (v9373 + v9261)
  t197 = (v9381 + v9283)
  t198 = (v9421 + v7596)
  t199 = (v9437 + v9429)
  t200 = (v9527 ^ v9525)
  t201 = (v9529 * v9525)
  t202 = (v9540 >> 0x3c)
  t203 = (v9549 >> 0x20)
  t204 = (v9551 >> (zext<64>(extract<7:0>(v9542)) & 0x3f))
  t205 = (v9558 ^ v9536)
  t206 = (v9576 ^ v9574)
  t207 = (v9578 * v9574)
  t208 = (v9589 >> 0x3c)
  t209 = (v9598 >> 0x20)
  t210 = (v9600 >> (zext<64>(extract<7:0>(v9591)) & 0x3f))
  t211 = (v9572 * v9525)
  t212 = (v9607 ^ v9585)
  t213 = (v9637 * v9574)
  t214 = (v9644 ^ v9633)
  t215 = (v9655 ^ v9648)
  t216 = (v9690 ^ v9677)
  t217 = (v9692 * v9677)
  t218 = (v9703 >> 0x3c)
  t219 = (v9712 >> 0x20)
  t220 = (v9714 >> (zext<64>(extract<7:0>(v9705)) & 0x3f))
  t221 = (v9721 ^ v9699)
  t222 = (v9728 * v9677)
  t223 = (v9735 ^ v9633)
  t224 = (v9757 ^ v9739)
  t225 = (v9759 | v9664)
  t226 = concat(0x0, ((v9789 == 1) ? 0x1 : 0x0))
  t227 = (v9795 ^ v9793)
  t228 = (v9797 * v9793)
  t229 = (v9808 >> 0x3c)
  t230 = (v9817 >> 0x20)
  t231 = (v9819 >> (zext<64>(extract<7:0>(v9810)) & 0x3f))
  t232 = (v9826 ^ v9804)
  t233 = (v9833 * v9793)
  t234 = (v9840 ^ v9633)
  t235 = (v9851 ^ v9844)
  t236 = concat(0x0, ((v9858 == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v9875)
  t238 = (v9894 * v9876)
  t239 = (v10038 - v9896)
  t240 = (v9896 + v9614)
  t241 = (v10058 + v10054)
  t242 = (v10093 * v9900)
  t243 = (v10095 - v10103)
  t244 = (v10119 + v10103)
  t245 = (v10127 + v10115)
  t246 = (v10876 * v9876)
  t247 = (v10890 + v10884)
  t248 = (v10918 + v10910)
  t249 = (v10947 + v10965)
  t250 = (v10955 - v10965)
  t251 = (v10996 + v10988)
  t252 = (v11664 ^ v11662)
  t253 = (v11666 * v11662)
  t254 = (v11677 >> 0x3c)
  t255 = (v11686 >> 0x20)
  t256 = (v11688 >> (zext<64>(extract<7:0>(v11679)) & 0x3f))
  t257 = (v11695 ^ v11673)
  t258 = (v11714 * v11662)
  t259 = (v11729 ^ v11725)
  t260 = (v11731 * v11725)
  t261 = (v11742 >> 0x3c)
  t262 = (v11751 >> 0x20)
  t263 = (v11753 >> (zext<64>(extract<7:0>(v11744)) & 0x3f))
  t264 = (v11721 ^ v9633)
  t265 = (v11760 ^ v11738)
  t266 = (v11787 * v11725)
  t267 = (v11800 ^ v11798)
  t268 = (v11804 * v11798)
  t269 = (v11815 >> 0x3c)
  t270 = (v11824 >> 0x20)
  t271 = (v11826 >> (zext<64>(extract<7:0>(v11817)) & 0x3f))
  t272 = (v11833 ^ v11811)
  t273 = (v11840 * v11798)
  t274 = (v11847 ^ v11794)
  t275 = (v11858 ^ v11851)
  t276 = (v11727 ^ v11867)
  t277 = (v11869 * v11867)
  t278 = (v11880 >> 0x3c)
  t279 = (v11889 >> 0x20)
  t280 = (v11891 >> (zext<64>(extract<7:0>(v11882)) & 0x3f))
  t281 = (v11898 ^ v11876)
  t282 = (v11905 * v11867)
  t283 = (v11912 ^ v11794)
  t284 = (v11925 ^ v11923)
  t285 = (v11927 * v11923)
  t286 = (v11938 >> 0x3c)
  t287 = (v11947 >> 0x20)
  t288 = (v11949 >> (zext<64>(extract<7:0>(v11940)) & 0x3f))
  t289 = (v11963 ^ v11916)
  t290 = (v11965 | v11860)
  t291 = (v11956 ^ v11934)
  t292 = (v11979 * v11923)
  t293 = (v11986 ^ v11794)
  t294 = (v11997 ^ v11990)
  t295 = zext<?>(v12048)
  t296 = (v12071 - v12042)
  t297 = (v12079 + v12087)
  t298 = (v12089 * v12049)
  t299 = (v11999 | v11972)
  t300 = concat(0x0, ((v12106 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v12112)
  t302 = (v12135 ^ v12133)
  t303 = (v12137 * v12133)
  t304 = (v12148 >> 0x3c)
  t305 = (v12157 >> 0x20)
  t306 = (v12159 >> (zext<64>(extract<7:0>(v12150)) & 0x3f))
  t307 = (v12166 ^ v12144)
  t308 = (v12173 * v12133)
  t309 = (v12180 ^ v11794)
  t310 = (v12191 - v12042)
  t311 = (v12212 - v12097)
  t312 = (v12228 + v12220)
  t313 = (v12230 * v12120)
  t314 = (v12199 + v12097)
  t315 = (v12255 + v12238)
  t316 = (v12307 - v12257)
  t317 = (v12691 - v12097)
  t318 = (v12699 - v12238)
  t319 = (v12707 - v12560)
  t320 = (v12723 + v12715)
  t321 = (v12733 + v12242)
  t322 = (v12741 + v12238)
  t323 = (v12749 + v12560)
  t324 = (v12765 + v12757)
  t325 = (v12798 * v12800)
  t326 = (v12808 * v12806)
  t327 = (v12814 * v12800)
  t328 = (v12849 + v12810)
  t329 = (v12898 + v10690)
  t330 = (v12810 - v12946)
  t331 = (v12964 + v12916)
  t332 = (v12821 - v12946)
  t333 = -(v12946)
  t334 = (v12988 * v12996)
  t335 = (v12980 - v12998)
  t336 = (v12956 - v12998)
  t337 = (v12972 + v12998)
  t338 = (v13026 * v13028)
  t339 = (v13010 - v13030)
  t340 = (v13002 - v13030)
  t341 = (v13018 + v13030)
  t342 = (v13042 - v13060)
  t343 = (v13050 + v13060)
  t344 = (v13094 - v13101)
  t345 = (v13111 + v13103)
  t346 = (v13127 - v13138)
  t347 = (v13156 + v13146)
  t348 = -(v13154)
  t349 = (v13180 - v13166)
  t350 = (v13166 + v13154)
  t351 = (v13204 | v13028)
  t352 = -(v13170)
  t353 = (v13232 * v13206)
  t354 = (v13188 - v13234)
  t355 = (v13224 - v13234)
  t356 = (v13196 + v13234)
  t357 = (v13246 - v13262)
  t358 = (v13254 + v13262)
  t359 = (v13316 * v13318)
  t360 = (v13324 + v13318)
  t361 = (v13361 & v13359)
  t362 = (v13349 & v13359)
  t363 = (v13377 >> 0x2a)
  t364 = zext<?>(v13397)
  t365 = zext<?>(v13413)
  t366 = zext<?>(v13437)
  t367 = (v13438 << 0x2a)
  t368 = (v13379 - v13453)
  t369 = (v13512 | v9759)
  t370 = (v13531 * v13533)
  t371 = (v13514 | v9657)
  t372 = concat(0xba311c, ((v13544 == 0) ? 0x1 : 0x0))
  t373 = concat(0x0, ((v13544 == 0) ? 0x1 : 0x0))
  t374 = zext<?>(v13571)
  t375 = zext<?>(v13574)
  t376 = zext<?>(v13582)
  t377 = (v13583 * v13533)
  t378 = (v13596 * v13594)
  t379 = (v13598 + v13535)
  t380 = (v13590 * v13529)
  t381 = (v13614 * v13533)
  t382 = (v13616 + v13453)
  t383 = (v13533 * v13594)
  t384 = (v13620 + v13610)
  t385 = (v13628 + v13610)
  t386 = (v13602 + v13650)
  t387 = (v13648 - v13650)
  t388 = (v13684 - v10288)
  t389 = (v13866 - v13873)
  t390 = (v13935 - v13914)
  t391 = (v13898 + v13945)
  t392 = (v13983 | v13990)
  t393 = (v13990 | v13981)
  t394 = (v14006 | v14038)
  t395 = (v14040 | v13999)
  t396 = (v14047 | v13811)
  t397 = (v14054 * v13686)
  t398 = (v14061 + v10288)
  t399 = (v14086 - v14084)
  t400 = (v13992 | v14038)
  t401 = (v14096 * v14088)
  t402 = (v14103 + v14084)
  t403 = (v14128 ^ v14126)
  t404 = (v14130 * v14126)
  t405 = (v14141 >> 0x3c)
  t406 = (v14150 >> 0x20)
  t407 = (v14152 >> (zext<64>(extract<7:0>(v14143)) & 0x3f))
  t408 = (v14159 ^ v14137)
  t409 = (v14084 ^ v14173)
  t410 = (v14175 * v14173)
  t411 = (v14186 >> 0x3c)
  t412 = (v14182 >> 0x20)
  t413 = (v14197 >> (zext<64>(extract<7:0>(v14190)) & 0x3f))
  t414 = (v14166 * v14126)
  t415 = (v14204 ^ v14188)
  t416 = (v14215 * v14173)
  t417 = (v14222 ^ v14211)
  t418 = (v14233 ^ v14226)
  t419 = (v14242 * v14235)
  t420 = (v14244 - v14250)
  t421 = (v14268 + v14258)
  t422 = (v14270 * v14288)
  t423 = (v14280 - v14290)
  t424 = (v14304 + v14302)
  t425 = (v14306 * v13999)
  t426 = (v14318 + v14290)
  t427 = (v14326 + v14314)
  t428 = -(v14363)
  t429 = (v14367 - v14012)
  t430 = (v14012 + v14363)
  t431 = -(v14355)
  t432 = (v14399 * v14391)
  t433 = (v14375 - v14401)
  t434 = (v14391 - v14401)
  t435 = (v14383 + v14401)
  t436 = (v14413 - v14431)
  t437 = (v14421 + v14431)
  t438 = (v14492 + v14500)
  t439 = (v14518 + v14510)
  t440 = (v14502 * v14288)
  t441 = (v14520 + v14530)
  t442 = (v14528 * v14553)
  t443 = (v14553 - v14561)
  t444 = (v14575 + v14565)
  t445 = (v14577 * v12113)
  t446 = (v14565 - v14585)
  t447 = (v14597 + v14589)
  t448 = (v14589 - v14607)
  t449 = (v14619 + v14611)
  t450 = (v14641 + v14573)
  t451 = (v14649 + v14585)
  t452 = (v14657 + v14607)
  t453 = (v14681 + v14673)
  t454 = (v14683 + v12779)
  t455 = (v14865 * v14863)
  t456 = (v14871 >> 0x20)
  t457 = (v14880 >> 0x3c)
  t458 = (v14873 >> (zext<64>(extract<7:0>(v14882)) & 0x3f))
  t459 = (v14889 ^ v14867)
  t460 = (v14898 * v14863)
  t461 = (v14905 ^ v14859)
  t462 = (v14861 << 0x30)
  t463 = (v14916 | v14755)
  t464 = (v14930 * v14909)
  t465 = -(v14932)
  t466 = (v14948 * v14909)
  t467 = (v14954 ^ v14859)
  t468 = (v14956 ^ v14950)
  t469 = (v14970 * v14909)
  t470 = (v14976 - v14972)
  t471 = extract<63:56>(v2048)
  t472 = extract<55:48>(v2048)
  t473 = extract<47:40>(v2048)
  t474 = extract<39:32>(v2048)
  t475 = extract<31:24>(v2048)
  t476 = extract<23:16>(v2048)
  t477 = extract<15:8>(v2048)
  t478 = extract<63:56>(v2050)
  t479 = extract<55:48>(v2050)
  t480 = extract<47:40>(v2050)
  t481 = extract<39:32>(v2050)
  t482 = extract<31:24>(v2050)
  t483 = extract<23:16>(v2050)
  t484 = extract<15:8>(v2050)
  t485 = extract<63:56>(v2054)
  t486 = extract<55:48>(v2054)
  t487 = extract<47:40>(v2054)
  t488 = extract<39:32>(v2054)
  t489 = extract<31:24>(v2054)
  t490 = extract<23:16>(v2054)
  t491 = extract<15:8>(v2054)
  t492 = extract<63:56>(v2058)
  t493 = extract<55:48>(v2058)
  t494 = extract<47:40>(v2058)
  t495 = extract<39:32>(v2058)
  t496 = extract<31:24>(v2058)
  t497 = extract<23:16>(v2058)
  t498 = extract<15:8>(v2058)
  t499 = extract<63:56>(v2056)
  t500 = extract<55:48>(v2056)
  t501 = extract<47:40>(v2056)
  t502 = extract<39:32>(v2056)
  t503 = extract<31:24>(v2056)
  t504 = extract<23:16>(v2056)
  t505 = extract<15:8>(v2056)
  t506 = extract<63:56>(v2051)
  t507 = extract<55:48>(v2051)
  t508 = extract<47:40>(v2051)
  t509 = extract<39:32>(v2051)
  t510 = extract<31:24>(v2051)
  t511 = extract<23:16>(v2051)
  t512 = extract<15:8>(v2051)
  t513 = extract<63:56>(v2053)
  t514 = extract<55:48>(v2053)
  t515 = extract<47:40>(v2053)
  t516 = extract<39:32>(v2053)
  t517 = extract<31:24>(v2053)
  t518 = extract<23:16>(v2053)
  t519 = extract<15:8>(v2053)
  t520 = extract<63:56>(v2055)
  t521 = extract<55:48>(v2055)
  t522 = extract<47:40>(v2055)
  t523 = extract<39:32>(v2055)
  t524 = extract<31:24>(v2055)
  t525 = extract<23:16>(v2055)
  t526 = extract<15:8>(v2055)
  t527 = extract<63:56>(v2057)
  t528 = extract<55:48>(v2057)
  t529 = extract<47:40>(v2057)
  t530 = extract<39:32>(v2057)
  t531 = extract<31:24>(v2057)
  t532 = extract<23:16>(v2057)
  t533 = extract<15:8>(v2057)
  t534 = extract<63:56>(v2403)
  t535 = extract<55:48>(v2403)
  t536 = extract<47:40>(v2403)
  t537 = extract<39:32>(v2403)
  t538 = extract<31:24>(v2403)
  t539 = extract<23:16>(v2403)
  t540 = extract<15:8>(v2403)
  t541 = extract<63:56>(v2059)
  t542 = extract<55:48>(v2059)
  t543 = extract<47:40>(v2059)
  t544 = extract<39:32>(v2059)
  t545 = extract<31:24>(v2059)
  t546 = extract<23:16>(v2059)
  t547 = extract<15:8>(v2059)
  t548 = extract<63:56>(v2049)
  t549 = extract<55:48>(v2049)
  t550 = extract<47:40>(v2049)
  t551 = extract<39:32>(v2049)
  t552 = extract<31:24>(v2049)
  t553 = extract<23:16>(v2049)
  t554 = extract<15:8>(v2049)
  t555 = extract<63:56>(v3388)
  t556 = extract<55:48>(v3388)
  t557 = extract<47:40>(v3388)
  t558 = extract<39:32>(v3388)
  t559 = extract<31:24>(v3388)
  t560 = extract<23:16>(v3388)
  t561 = extract<15:8>(v3388)
  t562 = extract<63:56>(v3403)
  t563 = extract<55:48>(v3403)
  t564 = extract<47:40>(v3403)
  t565 = extract<39:32>(v3403)
  t566 = extract<31:24>(v3403)
  t567 = extract<23:16>(v3403)
  t568 = extract<15:8>(v3403)
  t569 = extract<63:56>(v3416)
  t570 = extract<55:48>(v3416)
  t571 = extract<47:40>(v3416)
  t572 = extract<39:32>(v3416)
  t573 = extract<31:24>(v3416)
  t574 = extract<23:16>(v3416)
  t575 = extract<15:8>(v3416)
  t576 = extract<63:56>(v3470)
  t577 = extract<55:48>(v3470)
  t578 = extract<47:40>(v3470)
  t579 = extract<39:32>(v3470)
  t580 = extract<31:24>(v3470)
  t581 = extract<23:16>(v3470)
  t582 = extract<15:8>(v3470)
  t583 = extract<63:56>(v3483)
  t584 = extract<55:48>(v3483)
  t585 = extract<47:40>(v3483)
  t586 = extract<39:32>(v3483)
  t587 = extract<31:24>(v3483)
  t588 = extract<23:16>(v3483)
  t589 = extract<15:8>(v3483)
  t590 = extract<63:56>(v3496)
  t591 = extract<55:48>(v3496)
  t592 = extract<47:40>(v3496)
  t593 = extract<39:32>(v3496)
  t594 = extract<31:24>(v3496)
  t595 = extract<23:16>(v3496)
  t596 = extract<15:8>(v3496)
  t597 = extract<63:56>(v3509)
  t598 = extract<55:48>(v3509)
  t599 = extract<47:40>(v3509)
  t600 = extract<39:32>(v3509)
  t601 = extract<31:24>(v3509)
  t602 = extract<23:16>(v3509)
  t603 = extract<15:8>(v3509)
  t604 = extract<63:56>(v3649)
  t605 = extract<55:48>(v3649)
  t606 = extract<47:40>(v3649)
  t607 = extract<39:32>(v3649)
  t608 = extract<31:24>(v3649)
  t609 = extract<23:16>(v3649)
  t610 = extract<15:8>(v3649)
  t611 = extract<63:56>(v3845)
  t612 = extract<55:48>(v3845)
  t613 = extract<47:40>(v3845)
  t614 = extract<39:32>(v3845)
  t615 = extract<31:24>(v3845)
  t616 = extract<23:16>(v3845)
  t617 = extract<15:8>(v3845)
  t618 = extract<63:56>(v3938)
  t619 = extract<55:48>(v3938)
  t620 = extract<47:40>(v3938)
  t621 = extract<39:32>(v3938)
  t622 = extract<31:24>(v3938)
  t623 = extract<23:16>(v3938)
  t624 = extract<15:8>(v3938)
  t625 = extract<31:0>(v3483)
  t626 = extract<63:56>(v4214)
  t627 = extract<55:48>(v4214)
  t628 = extract<47:40>(v4214)
  t629 = extract<39:32>(v4214)
  t630 = extract<31:24>(v4214)
  t631 = extract<23:16>(v4214)
  t632 = extract<15:8>(v4214)
  t633 = extract<63:56>(v4626)
  t634 = extract<55:48>(v4626)
  t635 = extract<47:40>(v4626)
  t636 = extract<39:32>(v4626)
  t637 = extract<31:24>(v4626)
  t638 = extract<23:16>(v4626)
  t639 = extract<15:8>(v4626)
  t640 = extract<63:56>(v4684)
  t641 = extract<55:48>(v4684)
  t642 = extract<47:40>(v4684)
  t643 = extract<39:32>(v4684)
  t644 = extract<31:24>(v4684)
  t645 = extract<23:16>(v4684)
  t646 = extract<15:8>(v4684)
  t647 = extract<63:56>(v5044)
  t648 = extract<55:48>(v5044)
  t649 = extract<47:40>(v5044)
  t650 = extract<39:32>(v5044)
  t651 = extract<31:24>(v5044)
  t652 = extract<23:16>(v5044)
  t653 = extract<15:8>(v5044)
  t654 = extract<63:56>((v4048 ^ v4624))
  t655 = extract<55:48>((v4048 ^ v4624))
  t656 = extract<47:40>((v4048 ^ v4624))
  t657 = extract<39:32>((v4048 ^ v4624))
  t658 = extract<31:24>((v4048 ^ v4624))
  t659 = extract<23:16>((v4048 ^ v4624))
  t660 = extract<15:8>((v4048 ^ v4624))
  t661 = extract<63:56>(v5163)
  t662 = extract<55:48>(v5163)
  t663 = extract<47:40>(v5163)
  t664 = extract<39:32>(v5163)
  t665 = extract<31:24>(v5163)
  t666 = extract<23:16>(v5163)
  t667 = extract<15:8>(v5163)
  t668 = extract<63:56>(v5266)
  t669 = extract<55:48>(v5266)
  t670 = extract<47:40>(v5266)
  t671 = extract<39:32>(v5266)
  t672 = extract<31:24>(v5266)
  t673 = extract<23:16>(v5266)
  t674 = extract<15:8>(v5266)
  t675 = (v5354 - v5361)
  t676 = (extract<31:0>(v5373) & extract<31:0>(v5299))
  t677 = extract<63:56>(v5376)
  t678 = extract<55:48>(v5376)
  t679 = extract<47:40>(v5376)
  t680 = extract<39:32>(v5376)
  t681 = extract<31:24>(v5375)
  t682 = extract<23:16>(v5375)
  t683 = extract<15:8>(v5375)
  t684 = extract<63:56>(v6063)
  t685 = extract<55:48>(v6063)
  t686 = extract<47:40>(v6063)
  t687 = extract<39:32>(v6063)
  t688 = extract<31:24>(v6063)
  t689 = extract<23:16>(v6063)
  t690 = extract<15:8>(v6063)
  t691 = (v6632 - v6639)
  t692 = ((v6647 == 1) ? 0x1 : 0x0)
  t693 = extract<63:56>(v6709)
  t694 = extract<55:48>(v6709)
  t695 = extract<47:40>(v6709)
  t696 = extract<39:32>(v6709)
  t697 = extract<31:24>(v6709)
  t698 = extract<23:16>(v6709)
  t699 = extract<15:8>(v6709)
  t700 = (v6733 - v6740)
  t701 = extract<63:56>(v6800)
  t702 = extract<55:48>(v6800)
  t703 = extract<47:40>(v6800)
  t704 = extract<39:32>(v6800)
  t705 = extract<31:24>(v6800)
  t706 = extract<23:16>(v6800)
  t707 = extract<15:8>(v6800)
  t708 = (v6824 - v6838)
  t709 = extract<63:56>(v7357)
  t710 = extract<55:48>(v7357)
  t711 = extract<47:40>(v7357)
  t712 = extract<39:32>(v7357)
  t713 = extract<31:24>(v7357)
  t714 = extract<23:16>(v7357)
  t715 = extract<15:8>(v7357)
  t716 = extract<63:56>(v7446)
  t717 = extract<55:48>(v7446)
  t718 = extract<47:40>(v7446)
  t719 = extract<39:32>(v7446)
  t720 = extract<31:24>(v7446)
  t721 = extract<23:16>(v7446)
  t722 = extract<15:8>(v7446)
  t723 = extract<31:0>(v7398)
  t724 = (0x1 | ((((v6748 == 1) ? 0x1 : 0x0) & ((v6647 == 1) ? 0x1 : 0x0)) & ((v6846 == 1) ? 0x1 : 0x0)))
  t725 = zext<?>(v7581)
  t726 = extract<63:56>(v7596)
  t727 = extract<55:48>(v7596)
  t728 = extract<47:40>(v7596)
  t729 = extract<39:32>(v7596)
  t730 = extract<31:24>(v7596)
  t731 = extract<23:16>(v7596)
  t732 = extract<15:8>(v7596)
  t733 = extract<63:56>(v7687)
  t734 = extract<55:48>(v7687)
  t735 = extract<47:40>(v7687)
  t736 = extract<39:32>(v7687)
  t737 = extract<31:24>(v7687)
  t738 = extract<23:16>(v7687)
  t739 = extract<15:8>(v7687)
  t740 = extract<63:56>(v7711)
  t741 = extract<55:48>(v7711)
  t742 = extract<47:40>(v7711)
  t743 = extract<39:32>(v7711)
  t744 = extract<31:24>(v7711)
  t745 = extract<23:16>(v7711)
  t746 = extract<15:8>(v7711)
  t747 = extract<63:56>(v7604)
  t748 = extract<55:48>(v7604)
  t749 = extract<47:40>(v7604)
  t750 = extract<39:32>(v7604)
  t751 = extract<31:24>(v7604)
  t752 = extract<23:16>(v7604)
  t753 = extract<15:8>(v7604)
  t754 = extract<63:56>(v7961)
  t755 = extract<55:48>(v7961)
  t756 = extract<47:40>(v7961)
  t757 = extract<39:32>(v7961)
  t758 = extract<31:24>(v7961)
  t759 = extract<23:16>(v7961)
  t760 = extract<15:8>(v7961)
  t761 = extract<63:56>(v7931)
  t762 = extract<55:48>(v7931)
  t763 = extract<47:40>(v7931)
  t764 = extract<39:32>(v7931)
  t765 = extract<31:24>(v7931)
  t766 = extract<23:16>(v7931)
  t767 = extract<15:8>(v7931)
  t768 = extract<63:56>(v8080)
  t769 = extract<55:48>(v8080)
  t770 = extract<47:40>(v8080)
  t771 = extract<39:32>(v8080)
  t772 = extract<31:24>(v8080)
  t773 = extract<23:16>(v8080)
  t774 = extract<15:8>(v8080)
  t775 = (0x1 | ((((v6647 == 1) ? 0x1 : 0x0) & ((v6846 == 1) ? 0x1 : 0x0)) & ((v6748 == 1) ? 0x1 : 0x0)))
  t776 = zext<?>(v8471)
  t777 = extract<63:56>(v8253)
  t778 = extract<55:48>(v8253)
  t779 = extract<47:40>(v8253)
  t780 = extract<39:32>(v8253)
  t781 = extract<31:24>(v8253)
  t782 = extract<23:16>(v8253)
  t783 = extract<15:8>(v8253)
  t784 = extract<63:56>(v8855)
  t785 = extract<55:48>(v8855)
  t786 = extract<47:40>(v8855)
  t787 = extract<39:32>(v8855)
  t788 = extract<31:24>(v8855)
  t789 = extract<23:16>(v8855)
  t790 = extract<15:8>(v8855)
  t791 = extract<63:56>(v8988)
  t792 = extract<55:48>(v8988)
  t793 = extract<47:40>(v8988)
  t794 = extract<39:32>(v8988)
  t795 = extract<31:24>(v8988)
  t796 = extract<23:16>(v8988)
  t797 = extract<15:8>(v8988)
  t798 = extract<63:56>(v9128)
  t799 = extract<55:48>(v9128)
  t800 = extract<47:40>(v9128)
  t801 = extract<39:32>(v9128)
  t802 = extract<31:24>(v9128)
  t803 = extract<23:16>(v9128)
  t804 = extract<15:8>(v9128)
  t805 = extract<63:56>(v9457)
  t806 = extract<55:48>(v9457)
  t807 = extract<47:40>(v9457)
  t808 = extract<39:32>(v9457)
  t809 = extract<31:24>(v9457)
  t810 = extract<23:16>(v9457)
  t811 = extract<15:8>(v9457)
  t812 = extract<63:56>(v9657)
  t813 = extract<55:48>(v9657)
  t814 = extract<47:40>(v9657)
  t815 = extract<39:32>(v9657)
  t816 = extract<31:24>(v9657)
  t817 = extract<23:16>(v9657)
  t818 = extract<15:8>(v9657)
  t819 = extract<63:56>(v9488)
  t820 = extract<55:48>(v9488)
  t821 = extract<47:40>(v9488)
  t822 = extract<39:32>(v9488)
  t823 = extract<31:24>(v9488)
  t824 = extract<23:16>(v9488)
  t825 = extract<15:8>(v9488)
  t826 = extract<63:56>(v9633)
  t827 = extract<55:48>(v9633)
  t828 = extract<47:40>(v9633)
  t829 = extract<39:32>(v9633)
  t830 = extract<31:24>(v9633)
  t831 = extract<23:16>(v9633)
  t832 = extract<15:8>(v9633)
  t833 = extract<63:56>(v9759)
  t834 = extract<55:48>(v9759)
  t835 = extract<47:40>(v9759)
  t836 = extract<39:32>(v9759)
  t837 = extract<31:24>(v9759)
  t838 = extract<23:16>(v9759)
  t839 = extract<15:8>(v9759)
  t840 = extract<63:56>(v9853)
  t841 = extract<55:48>(v9853)
  t842 = extract<47:40>(v9853)
  t843 = extract<39:32>(v9853)
  t844 = extract<31:24>(v9853)
  t845 = extract<23:16>(v9853)
  t846 = extract<15:8>(v9853)
  t847 = (extract<31:0>(v9873) & extract<31:0>(v9791))
  t848 = extract<63:56>(v9876)
  t849 = extract<55:48>(v9876)
  t850 = extract<47:40>(v9876)
  t851 = extract<39:32>(v9876)
  t852 = extract<31:24>(v9875)
  t853 = extract<23:16>(v9875)
  t854 = extract<15:8>(v9875)
  t855 = extract<63:56>(v10135)
  t856 = extract<55:48>(v10135)
  t857 = extract<47:40>(v10135)
  t858 = extract<39:32>(v10135)
  t859 = extract<31:24>(v10135)
  t860 = extract<23:16>(v10135)
  t861 = extract<15:8>(v10135)
  t862 = extract<63:56>(v10638)
  t863 = extract<55:48>(v10638)
  t864 = extract<47:40>(v10638)
  t865 = extract<39:32>(v10638)
  t866 = extract<31:24>(v10638)
  t867 = extract<23:16>(v10638)
  t868 = extract<15:8>(v10638)
  t869 = extract<63:56>(v10651)
  t870 = extract<55:48>(v10651)
  t871 = extract<47:40>(v10651)
  t872 = extract<39:32>(v10651)
  t873 = extract<31:24>(v10651)
  t874 = extract<23:16>(v10651)
  t875 = extract<15:8>(v10651)
  t876 = extract<63:56>(v10664)
  t877 = extract<55:48>(v10664)
  t878 = extract<47:40>(v10664)
  t879 = extract<39:32>(v10664)
  t880 = extract<31:24>(v10664)
  t881 = extract<23:16>(v10664)
  t882 = extract<15:8>(v10664)
  t883 = extract<63:56>(v10690)
  t884 = extract<55:48>(v10690)
  t885 = extract<47:40>(v10690)
  t886 = extract<39:32>(v10690)
  t887 = extract<31:24>(v10690)
  t888 = extract<23:16>(v10690)
  t889 = extract<15:8>(v10690)
  t890 = extract<63:56>(v10703)
  t891 = extract<55:48>(v10703)
  t892 = extract<47:40>(v10703)
  t893 = extract<39:32>(v10703)
  t894 = extract<31:24>(v10703)
  t895 = extract<23:16>(v10703)
  t896 = extract<15:8>(v10703)
  t897 = extract<63:56>(v10716)
  t898 = extract<55:48>(v10716)
  t899 = extract<47:40>(v10716)
  t900 = extract<39:32>(v10716)
  t901 = extract<31:24>(v10716)
  t902 = extract<23:16>(v10716)
  t903 = extract<15:8>(v10716)
  t904 = extract<63:56>(v10729)
  t905 = extract<55:48>(v10729)
  t906 = extract<47:40>(v10729)
  t907 = extract<39:32>(v10729)
  t908 = extract<31:24>(v10729)
  t909 = extract<23:16>(v10729)
  t910 = extract<15:8>(v10729)
  t911 = extract<63:56>(v10757)
  t912 = extract<55:48>(v10757)
  t913 = extract<47:40>(v10757)
  t914 = extract<39:32>(v10757)
  t915 = extract<31:24>(v10757)
  t916 = extract<23:16>(v10757)
  t917 = extract<15:8>(v10757)
  t918 = extract<63:56>(v10969)
  t919 = extract<55:48>(v10969)
  t920 = extract<47:40>(v10969)
  t921 = extract<39:32>(v10969)
  t922 = extract<31:24>(v10969)
  t923 = extract<23:16>(v10969)
  t924 = extract<15:8>(v10969)
  t925 = extract<63:56>(v11396)
  t926 = extract<55:48>(v11396)
  t927 = extract<47:40>(v11396)
  t928 = extract<39:32>(v11396)
  t929 = extract<31:24>(v11396)
  t930 = extract<23:16>(v11396)
  t931 = extract<15:8>(v11396)
  t932 = extract<63:56>(v11767)
  t933 = extract<55:48>(v11767)
  t934 = extract<47:40>(v11767)
  t935 = extract<39:32>(v11767)
  t936 = extract<31:24>(v11767)
  t937 = extract<23:16>(v11767)
  t938 = extract<15:8>(v11767)
  t939 = (v9875 & 0x1)
  t940 = extract<63:56>(v12049)
  t941 = extract<55:48>(v12049)
  t942 = extract<47:40>(v12049)
  t943 = extract<39:32>(v12049)
  t944 = extract<31:24>(v12048)
  t945 = extract<23:16>(v12048)
  t946 = extract<15:8>(v12048)
  t947 = (extract<31:0>(v12110) & 0x1)
  t948 = extract<63:56>(v12113)
  t949 = extract<55:48>(v12113)
  t950 = extract<47:40>(v12113)
  t951 = extract<39:32>(v12113)
  t952 = extract<31:24>(v12112)
  t953 = extract<23:16>(v12112)
  t954 = extract<15:8>(v12112)
  t955 = extract<63:56>(v12242)
  t956 = extract<55:48>(v12242)
  t957 = extract<47:40>(v12242)
  t958 = extract<39:32>(v12242)
  t959 = extract<31:24>(v12242)
  t960 = extract<23:16>(v12242)
  t961 = extract<15:8>(v12242)
  t962 = extract<63:56>(v12779)
  t963 = extract<55:48>(v12779)
  t964 = extract<47:40>(v12779)
  t965 = extract<39:32>(v12779)
  t966 = extract<31:24>(v12779)
  t967 = extract<23:16>(v12779)
  t968 = extract<15:8>(v12779)
  t969 = extract<63:56>(v13206)
  t970 = extract<55:48>(v13206)
  t971 = extract<47:40>(v13206)
  t972 = extract<39:32>(v13206)
  t973 = extract<31:24>(v13206)
  t974 = extract<23:16>(v13206)
  t975 = extract<15:8>(v13206)
  t976 = extract<31:0>(v13381)
  t977 = (v13370 - v13363)
  t978 = (extract<31:0>(v13381) + zext<?>(v13407))
  t979 = (v13413 - (v13397 + zext<?>(v13431)))
  t980 = ((v13544 == 0) ? 0x1 : 0x0)
  t981 = zext<?>(v13570)
  t982 = (v13571 & 0x1)
  t983 = (v13574 | v12112)
  t984 = extract<63:56>(v13686)
  t985 = extract<55:48>(v13686)
  t986 = extract<47:40>(v13686)
  t987 = extract<39:32>(v13686)
  t988 = extract<31:24>(v13686)
  t989 = extract<23:16>(v13686)
  t990 = extract<15:8>(v13686)
  t991 = extract<63:56>(v13741)
  t992 = extract<55:48>(v13741)
  t993 = extract<47:40>(v13741)
  t994 = extract<39:32>(v13741)
  t995 = extract<31:24>(v13741)
  t996 = extract<23:16>(v13741)
  t997 = extract<15:8>(v13741)
  t998 = extract<63:56>(v13084)
  t999 = extract<55:48>(v13084)
  t1000 = extract<47:40>(v13084)
  t1001 = extract<39:32>(v13084)
  t1002 = extract<31:24>(v13084)
  t1003 = extract<23:16>(v13084)
  t1004 = extract<15:8>(v13084)
  t1005 = extract<63:56>(v13288)
  t1006 = extract<55:48>(v13288)
  t1007 = extract<47:40>(v13288)
  t1008 = extract<39:32>(v13288)
  t1009 = extract<31:24>(v13288)
  t1010 = extract<23:16>(v13288)
  t1011 = extract<15:8>(v13288)
  t1012 = extract<63:56>(v13328)
  t1013 = extract<55:48>(v13328)
  t1014 = extract<47:40>(v13328)
  t1015 = extract<39:32>(v13328)
  t1016 = extract<31:24>(v13328)
  t1017 = extract<23:16>(v13328)
  t1018 = extract<15:8>(v13328)
  t1019 = extract<63:56>(v13521)
  t1020 = extract<55:48>(v13521)
  t1021 = extract<47:40>(v13521)
  t1022 = extract<39:32>(v13521)
  t1023 = extract<31:24>(v13521)
  t1024 = extract<23:16>(v13521)
  t1025 = extract<15:8>(v13521)
  t1026 = extract<63:56>(v13682)
  t1027 = extract<55:48>(v13682)
  t1028 = extract<47:40>(v13682)
  t1029 = extract<39:32>(v13682)
  t1030 = extract<31:24>(v13682)
  t1031 = extract<23:16>(v13682)
  t1032 = extract<15:8>(v13682)
  t1033 = extract<63:56>(v13906)
  t1034 = extract<55:48>(v13906)
  t1035 = extract<47:40>(v13906)
  t1036 = extract<39:32>(v13906)
  t1037 = extract<31:24>(v13906)
  t1038 = extract<23:16>(v13906)
  t1039 = extract<15:8>(v13906)
  t1040 = extract<63:56>(v14065)
  t1041 = extract<55:48>(v14065)
  t1042 = extract<47:40>(v14065)
  t1043 = extract<39:32>(v14065)
  t1044 = extract<31:24>(v14065)
  t1045 = extract<23:16>(v14065)
  t1046 = extract<15:8>(v14065)
  t1047 = extract<63:56>(v14107)
  t1048 = extract<55:48>(v14107)
  t1049 = extract<47:40>(v14107)
  t1050 = extract<39:32>(v14107)
  t1051 = extract<31:24>(v14107)
  t1052 = extract<23:16>(v14107)
  t1053 = extract<15:8>(v14107)
  t1054 = extract<63:56>(v14334)
  t1055 = extract<55:48>(v14334)
  t1056 = extract<47:40>(v14334)
  t1057 = extract<39:32>(v14334)
  t1058 = extract<31:24>(v14334)
  t1059 = extract<23:16>(v14334)
  t1060 = extract<15:8>(v14334)
  t1061 = extract<63:56>(v14457)
  t1062 = extract<55:48>(v14457)
  t1063 = extract<47:40>(v14457)
  t1064 = extract<39:32>(v14457)
  t1065 = extract<31:24>(v14457)
  t1066 = extract<23:16>(v14457)
  t1067 = extract<15:8>(v14457)
  t1068 = extract<63:56>(v14534)
  t1069 = extract<55:48>(v14534)
  t1070 = extract<47:40>(v14534)
  t1071 = extract<39:32>(v14534)
  t1072 = extract<31:24>(v14534)
  t1073 = extract<23:16>(v14534)
  t1074 = extract<15:8>(v14534)
  t1075 = extract<63:56>(v14737)
  t1076 = extract<55:48>(v14737)
  t1077 = extract<47:40>(v14737)
  t1078 = extract<39:32>(v14737)
  t1079 = extract<31:24>(v14737)
  t1080 = extract<23:16>(v14737)
  t1081 = extract<15:8>(v14737)
  t1082 = extract<63:56>(v14745)
  t1083 = extract<55:48>(v14745)
  t1084 = extract<47:40>(v14745)
  t1085 = extract<39:32>(v14745)
  t1086 = extract<31:24>(v14745)
  t1087 = extract<23:16>(v14745)
  t1088 = extract<15:8>(v14745)
  t1089 = extract<63:56>(v14777)
  t1090 = extract<55:48>(v14777)
  t1091 = extract<47:40>(v14777)
  t1092 = extract<39:32>(v14777)
  t1093 = extract<31:24>(v14777)
  t1094 = extract<23:16>(v14777)
  t1095 = extract<15:8>(v14777)
  t1096 = extract<7:0>(v14923)
  t1097 = (0x2 * extract<7:0>(v14923))
  t1098 = (0x3 * extract<7:0>(v14923))
  t1099 = (0x4 * extract<7:0>(v14923))
  t1100 = (0x5 * extract<7:0>(v14923))
  t1101 = (0x6 * extract<7:0>(v14923))
  t1102 = (0x7 * extract<7:0>(v14923))
  t1103 = (0x8 * extract<7:0>(v14923))
  t1104 = (0x9 * extract<7:0>(v14923))
  t1105 = (0xa * extract<7:0>(v14923))
  t1106 = (0xb * extract<7:0>(v14923))
  t1107 = (0xc * extract<7:0>(v14923))
  t1108 = (0xd * extract<7:0>(v14923))
  t1109 = (0xe * extract<7:0>(v14923))
  t1110 = (0xf * extract<7:0>(v14923))
  t1111 = (0x10 * extract<7:0>(v14923))
  t1112 = (0x11 * extract<7:0>(v14923))
  t1113 = (0x12 * extract<7:0>(v14923))
  t1114 = (0x13 * extract<7:0>(v14923))
  t1115 = (0x14 * extract<7:0>(v14923))
  t1116 = (0x15 * extract<7:0>(v14923))
  t1117 = (0x16 * extract<7:0>(v14923))
  t1118 = (0x17 * extract<7:0>(v14923))
  t1119 = (0x18 * extract<7:0>(v14923))
  t1120 = (0x19 * extract<7:0>(v14923))
  t1121 = (0x1a * extract<7:0>(v14923))
  t1122 = (0x1b * extract<7:0>(v14923))
  t1123 = (0x1c * extract<7:0>(v14923))
  t1124 = (0x1d * extract<7:0>(v14923))
  t1125 = (0x1e * extract<7:0>(v14923))
  t1126 = (0x1f * extract<7:0>(v14923))
  t1127 = (0x20 * extract<7:0>(v14923))
  t1128 = (0x21 * extract<7:0>(v14923))
  t1129 = (0x22 * extract<7:0>(v14923))
  t1130 = (0x23 * extract<7:0>(v14923))
  t1131 = (0x24 * extract<7:0>(v14923))
  t1132 = (0x25 * extract<7:0>(v14923))
  t1133 = (0x26 * extract<7:0>(v14923))
  t1134 = (0x27 * extract<7:0>(v14923))
  t1135 = (0x28 * extract<7:0>(v14923))
  t1136 = (0x29 * extract<7:0>(v14923))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140181e69: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f3e5f1: mov rbp, rsp
    rbp = v2770;

    // 0x141f3e5fb: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141f3e603: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141f3e612: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141f3e64b: mov r8, rcx
    r8 = v2838;

    // 0x141f3e64e: mov r10, rcx
    r10 = v2838;

    // 0x141f3e651: xor r8, rsi
    r8 = v2840;

    // 0x141f3e658: mov rcx, r8
    rcx = v2853;

    // 0x141f3e65f: mov r9, r8
    r9 = v2853;

    // 0x141f3e66c: mov r11, r9
    r11 = v2882;

    // 0x141f3e679: mov r9, r10
    r9 = v2844;

    // 0x141f3e67c: mov rbx, r10
    rbx = v2844;

    // 0x141f3e67f: xor r9, r8
    r9 = v2891;

    // 0x141f3e686: mov rcx, r9
    rcx = v2904;

    // 0x141f3e68d: mov r10, r9
    r10 = v2904;

    // 0x141f3e6d1: mov r8, rbx
    r8 = v2895;

    // 0x141f3e6d4: mov r13, rbx
    r13 = v2895;

    // 0x141f3e6db: xor r8, rsi
    r8 = v2993;

    // 0x141f3e6e2: mov rcx, r8
    rcx = v3017;

    // 0x141f3e6e9: mov r9, r8
    r9 = v3017;

    // 0x141f3e6fa: mov rbx, r11
    rbx = v2933;

    // 0x141f3e730: mov r8, r13
    r8 = v2997;

    // 0x141f3e733: xor r8, rsi
    r8 = v3115;

    // 0x141f3e73a: mov rcx, r8
    rcx = v3126;

    // 0x141f3e741: mov r9, r8
    r9 = v3126;

    // 0x141f3e77e: mov r8, rsi
    r8 = v3168;

    // 0x141f3e788: imul rsi, r8
    rsi = v3220;

    // 0x141f3e78c: mov r13, r8
    r13 = v3213;

    // 0x141f3e7a3: mov r9, r8
    r9 = v3245;

    // 0x141f3e7d2: mov rcx, r14
    rcx = v2807;

    // 0x141f3e7e4: mov rbx, r15
    rbx = v2792;

    // 0x141f3e804: add rdx, rdi
    rdx = v3344;

    // 0x141f3e807: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141f3e812: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141f3e823: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141f3e82c: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141f3e83b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141f3e868: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x141f3e870: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141f3e87f: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141f3e88e: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141f3e89d: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141f3e8ac: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x141f3e8dd: imul r8, r13
    r8 = v3556;

    // 0x141f3e8f1: add rdx, rdi
    rdx = v3586;

    // 0x141f3e920: add r14, rdx
    r14 = t1;

    // 0x141f3e934: mov r8, r10
    r8 = v3401;

    // 0x141f3e937: mov r15, r10
    r15 = v3401;

    // 0x141f3e952: mov r14, r8
    r14 = v3718;

    // 0x141f3e95c: mov r14, r15
    r14 = v3681;

    // 0x141f3e992: add rdx, r15
    rdx = v3800;

    // 0x141f3e9a2: mov r10, r9
    r10 = v3468;

    // 0x141f3e9a5: sub r10, r8
    r10 = t2;

    // 0x141f3e9a8: add r14, r10
    r14 = t3;

    // 0x141f3e9b5: add r8, r14
    r8 = t4;

    // 0x141f3e9d6: add r9, r14
    r9 = t5;

    // 0x141f3e9dc: sub r15, r9
    r15 = t6;

    // 0x141f3e9e9: add r9, r15
    r9 = t7;

    // 0x141f3e9ec: add r14, r10
    r14 = t8;

    // 0x141f3e9f9: add r8, r14
    r8 = t9;

    // 0x141f3e9fc: imul r9, r13
    r9 = v3908;

    // 0x141f3ea00: add r8, r9
    r8 = t10;

    // 0x141f3ea25: imul r10, r13
    r10 = v3976;

    // 0x141f3ea39: add r14, r9
    r14 = v4010;

    // 0x141f3ea6e: mov r9, rax
    r9 = v2820;

    // 0x141f3ea91: imul r10, r13
    r10 = v4088;

    // 0x141f3eae4: mov esi, dword ptr [rbp - 0xd8]
    rsi = t11;

    // 0x141f3eaea: xor rsi, r9
    rsi = t12;

    // 0x141f3eaed: and rsi, rdi
    rsi = t13;

    // 0x141f3eb01: mov rdi, rax
    rdi = v2820;

    // 0x141f3eb31: imul r9, r13
    r9 = v4253;

    // 0x141f3eb35: mov r8, r13
    r8 = v3226;

    // 0x141f3eb3f: mov r13, qword ptr [rbp - 0x110]
    r13 = v3277;

    // 0x141f3eb46: imul rdi, r13
    rdi = v4305;

    // 0x141f3eb4a: mov rsi, r11
    rsi = v3312;

    // 0x141f3eb6a: mov r14, qword ptr [rbp - 0x78]
    r14 = v3245;

    // 0x141f3eb72: add r10, r9
    r10 = v4366;

    // 0x141f3ebd0: imul r9, r8
    r9 = v4437;

    // 0x141f3ebdb: imul rax, r13
    rax = v4476;

    // 0x141f3ebfc: mov r8, r14
    r8 = v4374;

    // 0x141f3ebff: add rdi, rsi
    rdi = v4539;

    // 0x141f3ec2a: mov rdi, rcx
    rdi = v3300;

    // 0x141f3ec41: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3483;

    // 0x141f3ec48: xor rcx, r11
    rcx = t14;

    // 0x141f3ec59: sub rcx, rax
    rcx = t15;

    // 0x141f3ec66: add rsi, rcx
    rsi = t16;

    // 0x141f3ec76: imul rsi, r13
    rsi = v4662;

    // 0x141f3ec7a: add rcx, rsi
    rcx = t17;

    // 0x141f3ec8c: xor r15, r11
    r15 = t18;

    // 0x141f3ec8f: shr r15, cl
    r15 = t19;

    // 0x141f3ec9c: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3416;

    // 0x141f3eca3: mov rsi, rdi
    rsi = v4736;

    // 0x141f3eca6: xor rsi, rax
    rsi = t20;

    // 0x141f3eca9: imul rsi, rax
    rsi = t21;

    // 0x141f3ecad: mov rcx, rsi
    rcx = v4747;

    // 0x141f3ecb0: shr rcx, 0x3c
    rcx = t22;

    // 0x141f3ecb4: mov r9, rsi
    r9 = v4747;

    // 0x141f3ecb7: shr r9, 0x20
    r9 = t23;

    // 0x141f3ecbb: shr r9, cl
    r9 = t24;

    // 0x141f3ecc8: mov r14, rdi
    r14 = v4736;

    // 0x141f3eccb: xor r14, r10
    r14 = t25;

    // 0x141f3ecce: imul r14, r10
    r14 = t26;

    // 0x141f3ecd2: mov rcx, r14
    rcx = v4787;

    // 0x141f3ecd5: shr rcx, 0x3c
    rcx = t27;

    // 0x141f3ece0: mov r12, r14
    r12 = v4787;

    // 0x141f3ece3: shr r12, 0x20
    r12 = t28;

    // 0x141f3ece7: shr r12, cl
    r12 = t29;

    // 0x141f3ecea: xor r9, rsi
    r9 = t30;

    // 0x141f3eced: imul r9, rax
    r9 = t31;

    // 0x141f3ecf1: xor r12, r14
    r12 = t32;

    // 0x141f3ecf4: imul r12, r10
    r12 = t33;

    // 0x141f3ecf8: xor r12, r9
    r12 = t34;

    // 0x141f3ed05: add rax, r12
    rax = t35;

    // 0x141f3ed12: mov r10, rdi
    r10 = v4736;

    // 0x141f3ed15: xor r10, rsi
    r10 = t36;

    // 0x141f3ed18: imul r10, rsi
    r10 = t37;

    // 0x141f3ed1c: mov rcx, r10
    rcx = v4877;

    // 0x141f3ed1f: shr rcx, 0x3c
    rcx = t38;

    // 0x141f3ed23: mov r14, r10
    r14 = v4877;

    // 0x141f3ed26: shr r14, 0x20
    r14 = t39;

    // 0x141f3ed2a: shr r14, cl
    r14 = t40;

    // 0x141f3ed2d: xor r14, r10
    r14 = t41;

    // 0x141f3ed30: imul r14, rsi
    r14 = t42;

    // 0x141f3ed34: xor r14, r9
    r14 = t43;

    // 0x141f3ed41: xor r10, r14
    r10 = t44;

    // 0x141f3ed4e: mov r14, rdi
    r14 = v4736;

    // 0x141f3ed51: xor r14, rsi
    r14 = t45;

    // 0x141f3ed54: imul r14, rsi
    r14 = t46;

    // 0x141f3ed58: mov rcx, r14
    rcx = v4944;

    // 0x141f3ed5b: shr rcx, 0x3c
    rcx = t47;

    // 0x141f3ed5f: mov r12, r14
    r12 = v4944;

    // 0x141f3ed62: shr r12, 0x20
    r12 = t48;

    // 0x141f3ed66: shr r12, cl
    r12 = t49;

    // 0x141f3ed69: xor r12, r14
    r12 = t50;

    // 0x141f3ed6c: imul r12, rsi
    r12 = t51;

    // 0x141f3ed70: xor r12, r9
    r12 = t52;

    // 0x141f3ed7d: xor rcx, r12
    rcx = t53;

    // 0x141f3ed80: mov rsi, r8
    rsi = v4551;

    // 0x141f3ed96: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3845;

    // 0x141f3eda9: mov rdx, r13
    rdx = v4313;

    // 0x141f3edac: mov r14, qword ptr [rbp - 0x10]
    r14 = v3938;

    // 0x141f3edb0: imul r14, r13
    r14 = v5042;

    // 0x141f3edbb: sub r8, r14
    r8 = t54;

    // 0x141f3edc6: mov r13, qword ptr [rbp - 0x30]
    r13 = v4118;

    // 0x141f3edca: imul r13, rdx
    r13 = v5095;

    // 0x141f3ede5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3403;

    // 0x141f3ede9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4214;

    // 0x141f3eded: sub rbx, rsi
    rbx = t55;

    // 0x141f3edf0: imul rbx, rdx
    rbx = v5149;

    // 0x141f3edf4: mov r11, rdx
    r11 = v5040;

    // 0x141f3edf7: add rbx, rsi
    rbx = t56;

    // 0x141f3ee08: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3300;

    // 0x141f3ee31: add r15, rdx
    r15 = t57;

    // 0x141f3ee34: imul r15, r11
    r15 = v5233;

    // 0x141f3ee4c: add r15, rdx
    r15 = t58;

    // 0x141f3ee58: or rcx, r10
    rcx = t59;

    // 0x141f3ee5b: sete dl
    rdx = t60;

    // 0x141f3ee68: mov r10, rdi
    r10 = v4736;

    // 0x141f3ee6b: mov r13, rdi
    r13 = v4736;

    // 0x141f3ee6e: xor r10, rsi
    r10 = t61;

    // 0x141f3ee71: imul r10, rsi
    r10 = t62;

    // 0x141f3ee75: mov rcx, r10
    rcx = v5314;

    // 0x141f3ee78: shr rcx, 0x3c
    rcx = t63;

    // 0x141f3ee7c: mov r12, r10
    r12 = v5314;

    // 0x141f3ee7f: shr r12, 0x20
    r12 = t64;

    // 0x141f3ee83: shr r12, cl
    r12 = t65;

    // 0x141f3ee86: xor r12, r10
    r12 = t66;

    // 0x141f3ee89: imul r12, rsi
    r12 = t67;

    // 0x141f3ee8d: xor r12, r9
    r12 = t68;

    // 0x141f3eea2: sete cl
    rcx = t69;

    // 0x141f3eea5: and ecx, edx
    rcx = t70;

    // 0x141f3eea7: mov rsi, rcx
    rsi = v5376;

    // 0x141f3eeb8: mov r10, qword ptr [rbp - 0x68]
    r10 = v2895;

    // 0x141f3eebc: xor r10, rdx
    r10 = v5396;

    // 0x141f3eec3: mov rcx, r10
    rcx = v5407;

    // 0x141f3eeca: mov r9, r10
    r9 = v5407;

    // 0x141f3eedf: mov rdx, r9
    rdx = v5447;

    // 0x141f3eee9: imul rax, rsi
    rax = t71;

    // 0x141f3eeed: mov rdi, rbx
    rdi = v5184;

    // 0x141f3eef2: mov r12, r11
    r12 = v5161;

    // 0x141f3ef06: sub r9, rax
    r9 = t72;

    // 0x141f3ef09: imul r9, rcx
    r9 = v5497;

    // 0x141f3ef0d: add r9, rax
    r9 = t73;

    // 0x141f3ef10: mov rax, rdx
    rax = v5454;

    // 0x141f3ef13: sub rax, r9
    rax = t74;

    // 0x141f3ef20: add rdx, rax
    rdx = t75;

    // 0x141f3ef2d: mov r14, qword ptr [rbp - 0x118]
    r14 = v2794;

    // 0x141f3ef34: mov rax, r14
    rax = v5539;

    // 0x141f3ef37: xor rax, rsi
    rax = v5537;

    // 0x141f3ef3e: mov rcx, rax
    rcx = v5550;

    // 0x141f3ef45: mov r10, rax
    r10 = v5550;

    // 0x141f3ef5c: mov rbx, r14
    rbx = v5539;

    // 0x141f3ef5f: xor rbx, r11
    rbx = v5586;

    // 0x141f3ef66: mov rcx, rbx
    rcx = v5597;

    // 0x141f3ef6d: mov rax, rbx
    rax = v5597;

    // 0x141f3ef84: mov r15, rdi
    r15 = v5471;

    // 0x141f3ef8d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3226;

    // 0x141f3ef98: imul rdx, rcx
    rdx = v5529;

    // 0x141f3efc4: mov rdi, r14
    rdi = v5539;

    // 0x141f3efc7: mov r10, r14
    r10 = v5539;

    // 0x141f3efca: xor r10, rsi
    r10 = v5715;

    // 0x141f3efd1: mov rcx, r10
    rcx = v5728;

    // 0x141f3efd8: mov r11, r10
    r11 = v5728;

    // 0x141f3efff: mov r14, rsi
    r14 = v5792;

    // 0x141f3f013: mov r10, rdi
    r10 = v5717;

    // 0x141f3f016: xor r10, rsi
    r10 = v5807;

    // 0x141f3f01d: mov rcx, r10
    rcx = v5818;

    // 0x141f3f024: mov r11, r10
    r11 = v5818;

    // 0x141f3f068: mov r10, rdi
    r10 = v5717;

    // 0x141f3f06b: xor r10, rsi
    r10 = v5911;

    // 0x141f3f072: mov rcx, r10
    rcx = v5922;

    // 0x141f3f079: mov r11, r10
    r11 = v5922;

    // 0x141f3f08d: add rdx, r9
    rdx = t76;

    // 0x141f3f090: sub r11, rdx
    r11 = t77;

    // 0x141f3f09d: add rsi, r11
    rsi = t78;

    // 0x141f3f0a6: mov r11, rax
    r11 = v5997;

    // 0x141f3f0b7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5008;

    // 0x141f3f0bb: mov r10, rdi
    r10 = v6019;

    // 0x141f3f0be: xor r10, rax
    r10 = v6017;

    // 0x141f3f0c5: mov rcx, r10
    rcx = v6030;

    // 0x141f3f0cc: mov r9, r10
    r9 = v6030;

    // 0x141f3f0da: add rsi, rdx
    rsi = v5969;

    // 0x141f3f0ee: mov rdx, rdi
    rdx = v6019;

    // 0x141f3f0f1: mov rbx, rdi
    rbx = v6019;

    // 0x141f3f0f4: xor rdx, rax
    rdx = v6082;

    // 0x141f3f0fb: mov rcx, rdx
    rcx = v6095;

    // 0x141f3f102: mov r10, rdx
    r10 = v6095;

    // 0x141f3f116: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3245;

    // 0x141f3f127: sub rcx, rsi
    rcx = t79;

    // 0x141f3f13f: mov r15, rcx
    r15 = v6180;

    // 0x141f3f15e: mov r11, rcx
    r11 = v6221;

    // 0x141f3f172: mov rdx, rbx
    rdx = v6086;

    // 0x141f3f175: xor rdx, rax
    rdx = v6236;

    // 0x141f3f17c: mov rcx, rdx
    rcx = v6247;

    // 0x141f3f183: mov r10, rdx
    r10 = v6247;

    // 0x141f3f1bc: mov rdx, rbx
    rdx = v6086;

    // 0x141f3f1bf: mov r12, rbx
    r12 = v6086;

    // 0x141f3f1c2: xor rdx, rax
    rdx = v6322;

    // 0x141f3f1c9: mov rcx, rdx
    rcx = v6335;

    // 0x141f3f1d0: mov r10, rdx
    r10 = v6335;

    // 0x141f3f211: mov rdx, r12
    rdx = v6326;

    // 0x141f3f214: xor rdx, rax
    rdx = v6426;

    // 0x141f3f21b: mov rcx, rdx
    rcx = v6437;

    // 0x141f3f222: mov r10, rdx
    r10 = v6437;

    // 0x141f3f236: lea r11, [rsi + r15]
    r11 = v6063;

    // 0x141f3f23a: sub r10, r11
    r10 = t80;

    // 0x141f3f247: add r14, r10
    r14 = t81;

    // 0x141f3f254: mov rdx, r13
    rdx = v5305;

    // 0x141f3f257: mov r10, r13
    r10 = v5305;

    // 0x141f3f25a: xor r10, rax
    r10 = t82;

    // 0x141f3f25d: imul r10, rax
    r10 = t83;

    // 0x141f3f261: mov rcx, r10
    rcx = v6517;

    // 0x141f3f264: shr rcx, 0x3c
    rcx = t84;

    // 0x141f3f268: mov r9, r10
    r9 = v6517;

    // 0x141f3f26b: shr r9, 0x20
    r9 = t85;

    // 0x141f3f26f: shr r9, cl
    r9 = t86;

    // 0x141f3f272: xor r9, r10
    r9 = t87;

    // 0x141f3f27f: mov r12, r13
    r12 = v5305;

    // 0x141f3f282: xor r12, r10
    r12 = t88;

    // 0x141f3f285: imul r12, r10
    r12 = t89;

    // 0x141f3f289: mov rcx, r12
    rcx = v6564;

    // 0x141f3f28c: shr rcx, 0x3c
    rcx = t90;

    // 0x141f3f290: mov r13, r12
    r13 = v6564;

    // 0x141f3f293: shr r13, 0x20
    r13 = t91;

    // 0x141f3f297: shr r13, cl
    r13 = t92;

    // 0x141f3f29a: imul r9, rax
    r9 = t93;

    // 0x141f3f29e: xor r13, r12
    r13 = t94;

    // 0x141f3f2a1: imul r13, r10
    r13 = t95;

    // 0x141f3f2b5: xor r13, r9
    r13 = t96;

    // 0x141f3f2cc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5044;

    // 0x141f3f2d0: lea rax, [rcx + rax]
    rax = t97;

    // 0x141f3f2d8: sete r12b
    r12 = t98;

    // 0x141f3f2ea: mov r13, rdx
    r13 = v6506;

    // 0x141f3f2ed: mov r8, rdx
    r8 = v6506;

    // 0x141f3f2f0: xor r8, rax
    r8 = t99;

    // 0x141f3f2f3: imul r8, rax
    r8 = t100;

    // 0x141f3f2f7: mov rcx, r8
    rcx = v6676;

    // 0x141f3f2fa: shr rcx, 0x3c
    rcx = t101;

    // 0x141f3f2fe: mov r10, r8
    r10 = v6676;

    // 0x141f3f301: shr r10, 0x20
    r10 = t102;

    // 0x141f3f305: shr r10, cl
    r10 = t103;

    // 0x141f3f312: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4018;

    // 0x141f3f319: mov rdi, qword ptr [rbp - 0x48]
    rdi = t104;

    // 0x141f3f321: xor r10, r8
    r10 = t105;

    // 0x141f3f324: imul r10, rax
    r10 = t106;

    // 0x141f3f328: xor r10, r9
    r10 = t107;

    // 0x141f3f338: sete bl
    rbx = t108;

    // 0x141f3f348: mov r8, r13
    r8 = v6665;

    // 0x141f3f34b: xor r8, rax
    r8 = t109;

    // 0x141f3f34e: imul r8, rax
    r8 = t110;

    // 0x141f3f352: mov rcx, r8
    rcx = v6767;

    // 0x141f3f355: shr rcx, 0x3c
    rcx = t111;

    // 0x141f3f359: mov r10, r8
    r10 = v6767;

    // 0x141f3f35c: shr r10, 0x20
    r10 = t112;

    // 0x141f3f360: shr r10, cl
    r10 = t113;

    // 0x141f3f363: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5111;

    // 0x141f3f367: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5126;

    // 0x141f3f36b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5163;

    // 0x141f3f373: xor r10, r8
    r10 = t114;

    // 0x141f3f376: imul r10, rax
    r10 = t115;

    // 0x141f3f37a: xor r10, r9
    r10 = t116;

    // 0x141f3f37d: and bl, r12b
    rbx = t117;

    // 0x141f3f38d: sete al
    rax = t118;

    // 0x141f3f393: and bl, al
    rbx = t119;

    // 0x141f3f395: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5008;

    // 0x141f3f39c: mov r13, r15
    r13 = v6655;

    // 0x141f3f3b8: mov r15, rcx
    r15 = v6861;

    // 0x141f3f3bb: mov rax, rcx
    rax = v6861;

    // 0x141f3f3c2: mov r9, r13
    r9 = v6865;

    // 0x141f3f3f0: or r8, r10
    r8 = v6995;

    // 0x141f3f3f6: mov r10, rax
    r10 = v6905;

    // 0x141f3f450: or r8, r15
    r8 = v7174;

    // 0x141f3f45d: mov r15, r8
    r15 = v7181;

    // 0x141f3f460: xor r15, r10
    r15 = v7188;

    // 0x141f3f467: mov rcx, r15
    rcx = v7199;

    // 0x141f3f46e: mov rax, r15
    rax = v7199;

    // 0x141f3f482: mov r12, r8
    r12 = v7181;

    // 0x141f3f485: xor r12, rdx
    r12 = v7228;

    // 0x141f3f48c: mov rcx, r12
    rcx = v7239;

    // 0x141f3f493: mov r9, r12
    r9 = v7239;

    // 0x141f3f49a: shr r9, cl
    r9 = v7254;

    // 0x141f3f4cd: mov rdx, r8
    rdx = v7181;

    // 0x141f3f4d0: xor rdx, rax
    rdx = v7313;

    // 0x141f3f4d7: mov rcx, rdx
    rcx = v7324;

    // 0x141f3f4de: mov r10, rdx
    r10 = v7324;

    // 0x141f3f4f2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4380;

    // 0x141f3f4f9: mov r15, qword ptr [rbp - 0x158]
    r15 = v5266;

    // 0x141f3f51b: sete r15b
    r15 = t120;

    // 0x141f3f530: xor r8, rax
    r8 = v7404;

    // 0x141f3f537: mov rcx, r8
    rcx = v7413;

    // 0x141f3f53e: mov rdx, r8
    rdx = v7413;

    // 0x141f3f552: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4553;

    // 0x141f3f559: mov r10, qword ptr [rbp - 0x90]
    r10 = v4684;

    // 0x141f3f56e: mov edi, r15d
    rdi = t121;

    // 0x141f3f571: and dil, r12b
    rdi = t122;

    // 0x141f3f58a: neg r11
    r11 = t123;

    // 0x141f3f58d: sub r11, r14
    r11 = v7503;

    // 0x141f3f59a: add rax, r11
    rax = t124;

    // 0x141f3f59d: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6063;

    // 0x141f3f5a4: add rcx, qword ptr [rbp - 0x130]
    rcx = t125;

    // 0x141f3f5ab: add rcx, qword ptr [rbp - 0x148]
    rcx = v7531;

    // 0x141f3f5b2: add rcx, r14
    rcx = v7539;

    // 0x141f3f5b5: mov rsi, rcx
    rsi = v7547;

    // 0x141f3f5c2: add rcx, rsi
    rcx = t126;

    // 0x141f3f5c5: and dil, dl
    rdi = t122;

    // 0x141f3f5c8: or dil, bl
    rdi = t127;

    // 0x141f3f5cb: movzx r10d, dil
    r10 = t128;

    // 0x141f3f5d7: add rcx, rax
    rcx = v7559;

    // 0x141f3f5da: mov r13, rcx
    r13 = v7596;

    // 0x141f3f5e1: mov r8, qword ptr [rbp - 0x38]
    r8 = v3649;

    // 0x141f3f5e5: sub r8, qword ptr [rbp - 0x58]
    r8 = t129;

    // 0x141f3f5e9: mov rax, r10
    rax = v7585;

    // 0x141f3f5ec: mov r15, qword ptr [rbp - 0x40]
    r15 = v5997;

    // 0x141f3f5f0: or rax, r15
    rax = v7629;

    // 0x141f3f5f3: mov rdi, rax
    rdi = v7631;

    // 0x141f3f5fa: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5376;

    // 0x141f3f5fe: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6167;

    // 0x141f3f605: or rdx, rcx
    rdx = v7651;

    // 0x141f3f608: or rdx, qword ptr [rbp - 0x68]
    rdx = t130;

    // 0x141f3f60c: mov rax, qword ptr [rbp - 0x80]
    rax = v5658;

    // 0x141f3f610: or rdx, rax
    rdx = t131;

    // 0x141f3f613: mov r12, qword ptr [rbp - 0x100]
    r12 = v6610;

    // 0x141f3f61a: or rdx, r12
    rdx = v7671;

    // 0x141f3f61d: or rdx, rdi
    rdx = v7680;

    // 0x141f3f620: imul r8, rdx
    r8 = t132;

    // 0x141f3f624: mov r11, rdx
    r11 = v7687;

    // 0x141f3f62b: add r8, qword ptr [rbp - 0x70]
    r8 = t133;

    // 0x141f3f633: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3401;

    // 0x141f3f63a: mov r14, qword ptr [rbp - 0x10]
    r14 = v6865;

    // 0x141f3f63e: sub rdx, r14
    rdx = v7730;

    // 0x141f3f65e: mov rbx, r15
    rbx = v7629;

    // 0x141f3f661: or rbx, r8
    rbx = v7766;

    // 0x141f3f664: or rbx, rax
    rbx = v7669;

    // 0x141f3f66e: imul rdx, rbx
    rdx = v7734;

    // 0x141f3f672: mov rax, qword ptr [rbp - 0x20]
    rax = v5008;

    // 0x141f3f676: sub rax, r14
    rax = v7815;

    // 0x141f3f67c: mov rbx, r12
    rbx = v7678;

    // 0x141f3f67f: or rbx, rcx
    rbx = v7653;

    // 0x141f3f686: mov rsi, r10
    rsi = v7585;

    // 0x141f3f689: or rsi, rbx
    rsi = v7835;

    // 0x141f3f690: add rdx, r14
    rdx = v7811;

    // 0x141f3f693: add rsi, rdx
    rsi = v7866;

    // 0x141f3f6a0: mov rax, qword ptr [rbp - 0x120]
    rax = v4626;

    // 0x141f3f6a7: imul rdx, rax
    rdx = t134;

    // 0x141f3f6ab: add rdx, qword ptr [rbp - 0x50]
    rdx = t135;

    // 0x141f3f6b8: mov r8, qword ptr [rbp - 0x128]
    r8 = v3496;

    // 0x141f3f6bf: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3388;

    // 0x141f3f6c6: sub rdi, r8
    rdi = t136;

    // 0x141f3f6c9: imul rdi, r11
    rdi = t137;

    // 0x141f3f6cd: add rdi, r8
    rdi = t138;

    // 0x141f3f6d0: mov r11, rdi
    r11 = v7923;

    // 0x141f3f6dd: imul r9, rax
    r9 = t139;

    // 0x141f3f6e1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3086;

    // 0x141f3f6e8: or rdi, qword ptr [rbp - 0xc0]
    rdi = v2964;

    // 0x141f3f6ef: mov r14, qword ptr [rbp - 0x168]
    r14 = v2673;

    // 0x141f3f6f9: mov rax, qword ptr [rbp - 0x38]
    rax = v7711;

    // 0x141f3f714: mov rax, rcx
    rax = v7653;

    // 0x141f3f723: or rcx, r15
    rcx = v7629;

    // 0x141f3f726: or rcx, r12
    rcx = v7678;

    // 0x141f3f730: or rcx, r10
    rcx = v7585;

    // 0x141f3f73e: add rdx, r9
    rdx = v7935;

    // 0x141f3f74f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3300;

    // 0x141f3f759: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3416;

    // 0x141f3f760: mov rdx, r8
    rdx = v8110;

    // 0x141f3f763: sub rdx, rsi
    rdx = t140;

    // 0x141f3f766: mov r9, rsi
    r9 = v8103;

    // 0x141f3f773: add rdx, rsi
    rdx = t141;

    // 0x141f3f776: mov r15, qword ptr [rbp - 0x90]
    r15 = v7793;

    // 0x141f3f77d: mov rsi, r15
    rsi = v8134;

    // 0x141f3f780: imul rsi, rdx
    rsi = v8126;

    // 0x141f3f78e: imul r11, r8
    r11 = t142;

    // 0x141f3f799: sub r11, r9
    r11 = t143;

    // 0x141f3f79c: sub r11, rsi
    r11 = t144;

    // 0x141f3f7a9: add rbx, r11
    rbx = t145;

    // 0x141f3f7b0: sub rdx, rsi
    rdx = t146;

    // 0x141f3f7b3: sub rdx, rbx
    rdx = v8189;

    // 0x141f3f7ca: add rsi, rax
    rsi = v8138;

    // 0x141f3f7cd: add rsi, rbx
    rsi = v8226;

    // 0x141f3f7d0: or r10, r12
    r10 = v7678;

    // 0x141f3f7d7: add rsi, rdx
    rsi = v8234;

    // 0x141f3f7e4: mov rax, rcx
    rax = v8101;

    // 0x141f3f7ea: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v3455;

    // 0x141f3f7fe: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3442;

    // 0x141f3f81b: mov r11, qword ptr [rbp - 0x78]
    r11 = v3245;

    // 0x141f3f822: or r12, qword ptr [rbp - 0xa8]
    r12 = v7766;

    // 0x141f3f829: mov rax, qword ptr [rbp - 0x150]
    rax = v6221;

    // 0x141f3f841: mov r8, rax
    r8 = v8348;

    // 0x141f3f844: mov rax, qword ptr [rbp - 0x160]
    rax = v5792;

    // 0x141f3f851: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3277;

    // 0x141f3f862: or rax, r12
    rax = v8323;

    // 0x141f3f865: mov rdx, rax
    rdx = v8384;

    // 0x141f3f870: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v3194;

    // 0x141f3f881: or r12, rdx
    r12 = v8411;

    // 0x141f3f884: or r12, r8
    r12 = v8418;

    // 0x141f3f887: mov al, byte ptr [rbp - 2]
    rax = t147;

    // 0x141f3f88a: and al, byte ptr [rbp - 0x30]
    rax = t148;

    // 0x141f3f88d: and al, byte ptr [rbp - 0x48]
    rax = t149;

    // 0x141f3f89f: or cl, al
    rcx = t150;

    // 0x141f3f8a1: movzx ecx, cl
    rcx = t151;

    // 0x141f3f8a7: or rcx, r12
    rcx = v8425;

    // 0x141f3f8aa: mov rax, rcx
    rax = v8482;

    // 0x141f3f8b4: add rdx, rdi
    rdx = v8496;

    // 0x141f3f8b7: add rax, r13
    rax = v8265;

    // 0x141f3f8ba: adc rdx, rbx
    rdx = v8282;

    // 0x141f3f8ec: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2794;

    // 0x141f3f8f3: mov r8, qword ptr [rbp - 0x170]
    r8 = v5193;

    // 0x141f3f90b: mov rbx, rcx
    rbx = v8581;

    // 0x141f3f90e: mov r13, qword ptr [rbp - 0x60]
    r13 = v5376;

    // 0x141f3f912: imul rax, r13
    rax = t152;

    // 0x141f3f920: mov r9, qword ptr [rbp - 0x120]
    r9 = v4626;

    // 0x141f3f927: imul r9, rcx
    r9 = t153;

    // 0x141f3f92b: sub rdi, rax
    rdi = t154;

    // 0x141f3f92e: mov rdx, rdi
    rdx = v8609;

    // 0x141f3f931: sub rdx, r8
    rdx = t155;

    // 0x141f3f934: add rdx, r9
    rdx = t156;

    // 0x141f3f937: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4583;

    // 0x141f3f941: mov r12, qword ptr [rbp - 0x68]
    r12 = v5477;

    // 0x141f3f945: imul rdx, r12
    rdx = v8627;

    // 0x141f3f949: sub rsi, rax
    rsi = t157;

    // 0x141f3f94c: sub rsi, rdx
    rsi = t158;

    // 0x141f3f94f: mov r8, rsi
    r8 = v8659;

    // 0x141f3f95c: add rsi, r8
    rsi = t159;

    // 0x141f3f95f: add rdi, rbx
    rdi = t160;

    // 0x141f3f962: mov rbx, qword ptr [rbp - 0x180]
    rbx = v5027;

    // 0x141f3f96d: mov r8, qword ptr [rbp - 0x178]
    r8 = v5214;

    // 0x141f3f974: sub r8, rax
    r8 = t161;

    // 0x141f3f977: add rcx, r8
    rcx = v8695;

    // 0x141f3f97a: add r8, rbx
    r8 = v8695;

    // 0x141f3f97d: add rax, qword ptr [rbp - 0x188]
    rax = t162;

    // 0x141f3f984: sub rdi, rdx
    rdi = t163;

    // 0x141f3f987: sub rcx, rdx
    rcx = t164;

    // 0x141f3f98a: sub r8, rdx
    r8 = t165;

    // 0x141f3f98d: add rax, rdx
    rax = t166;

    // 0x141f3f990: mov r11, qword ptr [rbp - 0x80]
    r11 = v5658;

    // 0x141f3f994: imul rsi, r11
    rsi = v8671;

    // 0x141f3f998: sub rdi, rsi
    rdi = t167;

    // 0x141f3f99b: sub rcx, rsi
    rcx = t168;

    // 0x141f3f99e: mov rdx, r8
    rdx = v8743;

    // 0x141f3f9a1: sub rdx, rsi
    rdx = t169;

    // 0x141f3f9a4: add rax, rsi
    rax = t170;

    // 0x141f3f9a7: mov r9, qword ptr [rbp - 0x40]
    r9 = v5997;

    // 0x141f3f9af: sub rcx, rdi
    rcx = v8773;

    // 0x141f3f9b2: sub rdx, rdi
    rdx = v8783;

    // 0x141f3f9b5: add rax, rdi
    rax = v8791;

    // 0x141f3f9b8: mov r8, qword ptr [rbp - 0x108]
    r8 = v6167;

    // 0x141f3f9c3: sub rdx, rcx
    rdx = v8813;

    // 0x141f3f9c6: add rax, rcx
    rax = v8821;

    // 0x141f3f9cd: add rax, rdx
    rax = v8843;

    // 0x141f3f9f5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3483;

    // 0x141f3f9fc: xor rcx, rdi
    rcx = t171;

    // 0x141f3fa09: imul rdx, rcx
    rdx = t172;

    // 0x141f3fa0d: mov rax, rcx
    rax = v8895;

    // 0x141f3fa1a: imul rax, rcx
    rax = t173;

    // 0x141f3fa1e: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v3470;

    // 0x141f3fa25: lea rsi, [rdx + rbx]
    rsi = t174;

    // 0x141f3fa29: imul rbx, rcx
    rbx = t175;

    // 0x141f3fa2d: add rbx, rdx
    rbx = t176;

    // 0x141f3fa30: mov rcx, r15
    rcx = v8134;

    // 0x141f3fa33: imul rcx, rsi
    rcx = v8918;

    // 0x141f3fa37: add rax, rcx
    rax = t177;

    // 0x141f3fa3a: sub rbx, rcx
    rbx = t178;

    // 0x141f3fa3d: sub rsi, rcx
    rsi = t179;

    // 0x141f3fa44: mov r15, r8
    r15 = v8829;

    // 0x141f3fa47: add rax, rbx
    rax = v8938;

    // 0x141f3fa4a: sub rsi, rbx
    rsi = v8954;

    // 0x141f3fa51: add rsi, rax
    rsi = v8968;

    // 0x141f3fa5b: mov rax, rdi
    rax = v8893;

    // 0x141f3fa5e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6865;

    // 0x141f3fa62: sub rax, rcx
    rax = v9007;

    // 0x141f3fa6d: add rax, rcx
    rax = v9009;

    // 0x141f3fa77: mov rax, qword ptr [rbp - 0x128]
    rax = v3496;

    // 0x141f3fa7e: sub rax, qword ptr [rbp - 0xb0]
    rax = t180;

    // 0x141f3fa8f: add rax, rcx
    rax = t181;

    // 0x141f3fa92: mov rcx, rax
    rcx = v9054;

    // 0x141f3fa95: mov rax, qword ptr [rbp - 0x70]
    rax = v7753;

    // 0x141f3fa9f: or rax, qword ptr [rbp - 0x20]
    rax = v7835;

    // 0x141f3faa3: or rax, qword ptr [rbp - 0x28]
    rax = v7631;

    // 0x141f3faab: add rax, qword ptr [rbp - 0xb8]
    rax = v8207;

    // 0x141f3fab9: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3509;

    // 0x141f3fac0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3416;

    // 0x141f3fac7: sub rax, rcx
    rax = t182;

    // 0x141f3faca: imul rax, qword ptr [rbp - 0x58]
    rax = t183;

    // 0x141f3facf: add rax, rcx
    rax = t184;

    // 0x141f3fae3: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3375;

    // 0x141f3faff: sub rdx, rax
    rdx = v9149;

    // 0x141f3fb19: add rdx, rax
    rdx = v9191;

    // 0x141f3fb1c: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7585;

    // 0x141f3fb27: add rdx, rsi
    rdx = v9193;

    // 0x141f3fb49: imul rax, r13
    rax = t185;

    // 0x141f3fb57: imul rsi, r13
    rsi = t186;

    // 0x141f3fb65: lea rdx, [rsi + rcx]
    rdx = t187;

    // 0x141f3fb69: imul rdx, r12
    rdx = v9259;

    // 0x141f3fb6d: sub rsi, rdx
    rsi = t188;

    // 0x141f3fb7a: add rdi, rsi
    rdi = t189;

    // 0x141f3fb7d: imul rdi, r11
    rdi = v9275;

    // 0x141f3fb81: sub rsi, rdi
    rsi = t190;

    // 0x141f3fb8e: add r8, rsi
    r8 = t191;

    // 0x141f3fb95: sub rsi, r8
    rsi = v9287;

    // 0x141f3fb98: add rcx, rsi
    rcx = t192;

    // 0x141f3fb9f: sub rsi, rcx
    rsi = v9309;

    // 0x141f3fbac: add r9, rsi
    r9 = t193;

    // 0x141f3fbb7: sub rsi, r9
    rsi = v9329;

    // 0x141f3fbc4: add r11, rsi
    r11 = t194;

    // 0x141f3fbcb: add rax, qword ptr [rbp - 0x138]
    rax = t195;

    // 0x141f3fbd2: add rax, rdx
    rax = t196;

    // 0x141f3fbd5: add rax, rdi
    rax = t197;

    // 0x141f3fbd8: add rax, r8
    rax = v9389;

    // 0x141f3fbdb: add rax, rcx
    rax = v9397;

    // 0x141f3fbde: add rax, r9
    rax = v9405;

    // 0x141f3fbe1: add rax, r11
    rax = v9413;

    // 0x141f3fbe4: add rax, qword ptr [rbp - 0x18]
    rax = t198;

    // 0x141f3fbf2: add rcx, rax
    rcx = t199;

    // 0x141f3fbf5: mov r12, r14
    r12 = v7948;

    // 0x141f3fbff: pop rbp
    rbp = v2057;

    // 0x1422843ef: mov rbp, rsp
    rbp = v9462;

    // 0x1422843f9: mov r13, r12
    r13 = v9447;

    // 0x1422843fc: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142284404: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v8855;

    // 0x14228440c: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v9226;

    // 0x14228442b: mov r15, rax
    r15 = v9503;

    // 0x14228443b: mov r11, rcx
    r11 = v9494;

    // 0x142284448: mov rsi, rdi
    rsi = v9488;

    // 0x14228444b: xor rsi, rdx
    rsi = t200;

    // 0x14228444e: imul rsi, rdx
    rsi = t201;

    // 0x142284452: mov rcx, rsi
    rcx = v9536;

    // 0x142284455: shr rcx, 0x3c
    rcx = t202;

    // 0x142284459: mov r8, rsi
    r8 = v9536;

    // 0x14228445c: shr r8, 0x20
    r8 = t203;

    // 0x142284460: shr r8, cl
    r8 = t204;

    // 0x142284463: xor r8, rsi
    r8 = t205;

    // 0x142284466: mov rbx, r8
    rbx = v9565;

    // 0x142284473: mov r8, rdi
    r8 = v9488;

    // 0x142284476: xor r8, rsi
    r8 = t206;

    // 0x142284479: imul r8, rsi
    r8 = t207;

    // 0x14228447d: mov rcx, r8
    rcx = v9585;

    // 0x142284480: shr rcx, 0x3c
    rcx = t208;

    // 0x142284484: mov r9, r8
    r9 = v9585;

    // 0x142284487: shr r9, 0x20
    r9 = t209;

    // 0x14228448b: shr r9, cl
    r9 = t210;

    // 0x142284498: imul rbx, rdx
    rbx = t211;

    // 0x14228449c: xor r9, r8
    r9 = t212;

    // 0x14228449f: imul r9, rsi
    r9 = t213;

    // 0x1422844a3: xor r9, rbx
    r9 = t214;

    // 0x1422844b0: xor rcx, r9
    rcx = t215;

    // 0x1422844b3: mov r9, rcx
    r9 = v9657;

    // 0x1422844ce: mov rsi, rdi
    rsi = v9488;

    // 0x1422844d1: xor rsi, rdx
    rsi = t216;

    // 0x1422844d4: imul rsi, rdx
    rsi = t217;

    // 0x1422844d8: mov rcx, rsi
    rcx = v9699;

    // 0x1422844db: shr rcx, 0x3c
    rcx = t218;

    // 0x1422844df: mov r8, rsi
    r8 = v9699;

    // 0x1422844e2: shr r8, 0x20
    r8 = t219;

    // 0x1422844e6: shr r8, cl
    r8 = t220;

    // 0x1422844e9: xor r8, rsi
    r8 = t221;

    // 0x1422844ec: imul r8, rdx
    r8 = t222;

    // 0x1422844f0: xor r8, rbx
    r8 = t223;

    // 0x142284501: xor rcx, r8
    rcx = t224;

    // 0x14228450d: or rcx, r9
    rcx = t225;

    // 0x142284510: sete dl
    rdx = t226;

    // 0x14228451d: mov r8, rdi
    r8 = v9488;

    // 0x142284520: xor r8, rsi
    r8 = t227;

    // 0x142284523: imul r8, rsi
    r8 = t228;

    // 0x142284527: mov rcx, r8
    rcx = v9804;

    // 0x14228452a: shr rcx, 0x3c
    rcx = t229;

    // 0x14228452e: mov r9, r8
    r9 = v9804;

    // 0x142284531: shr r9, 0x20
    r9 = t230;

    // 0x142284535: shr r9, cl
    r9 = t231;

    // 0x142284538: xor r9, r8
    r9 = t232;

    // 0x14228453b: imul r9, rsi
    r9 = t233;

    // 0x14228453f: xor r9, rbx
    r9 = t234;

    // 0x14228454c: xor rcx, r9
    rcx = t235;

    // 0x14228455b: sete cl
    rcx = t236;

    // 0x14228455e: and ecx, edx
    rcx = t237;

    // 0x142284568: imul rdx, rcx
    rdx = t238;

    // 0x14228456c: mov rbx, rcx
    rbx = v9876;

    // 0x1422845d3: or rcx, rdi
    rcx = v9960;

    // 0x1422845dd: mov rsi, r8
    rsi = v10024;

    // 0x1422845e0: mov r9, r8
    r9 = v10024;

    // 0x1422845e9: sub rax, rdx
    rax = t239;

    // 0x1422845ec: imul rax, rcx
    rax = v10046;

    // 0x1422845f0: add rdx, r11
    rdx = t240;

    // 0x1422845f3: add rdx, rax
    rdx = t241;

    // 0x142284617: imul r8, rbx
    r8 = t242;

    // 0x14228461b: sub rax, r8
    rax = t243;

    // 0x14228461e: imul rax, rcx
    rax = v10107;

    // 0x142284625: add r11, r8
    r11 = t244;

    // 0x142284628: add r11, rax
    r11 = t245;

    // 0x14228462f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1422846aa: mov r11, qword ptr [r13 + 0x198]
    r11 = v9207;

    // 0x1422846c9: mov rsi, r11
    rsi = v10308;

    // 0x1422846d3: mov rcx, rsi
    rcx = v10326;

    // 0x1422846da: mov r8, rsi
    r8 = v10326;

    // 0x1422846f1: mov rbx, r11
    rbx = v10308;

    // 0x1422846fb: mov rcx, rbx
    rcx = v10373;

    // 0x142284702: mov r14, rbx
    r14 = v10373;

    // 0x142284724: mov r10, r11
    r10 = v10308;

    // 0x14228472e: mov rcx, r10
    rcx = v10435;

    // 0x142284735: mov rbx, r10
    rbx = v10435;

    // 0x142284763: mov rbx, qword ptr [rbp - 0x80]
    rbx = v9490;

    // 0x142284778: imul r12, rdi
    r12 = v10194;

    // 0x142284780: imul r15, rdi
    r15 = v10232;

    // 0x142284788: mov r12, rdi
    r12 = v9960;

    // 0x1422847ae: mov rdi, r11
    rdi = v10308;

    // 0x1422847b8: mov rcx, rdi
    rcx = v10598;

    // 0x1422847bf: mov rax, rdi
    rax = v10598;

    // 0x1422847d0: mov rcx, qword ptr [r13]
    rcx = v7604;

    // 0x1422847db: mov rcx, qword ptr [r13 + 8]
    rcx = v7961;

    // 0x1422847e3: mov rcx, qword ptr [r13 + 0x30]
    rcx = v7931;

    // 0x1422847eb: mov rcx, qword ptr [r13 + 0x48]
    rcx = v7874;

    // 0x1422847f3: mov rcx, qword ptr [r13 + 0x50]
    rcx = v8080;

    // 0x1422847fb: mov rcx, qword ptr [r13 + 0x88]
    rcx = v8253;

    // 0x142284809: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x142284817: mov rcx, qword ptr [r13 + 0xf8]
    rcx = v2053;

    // 0x142284825: mov rcx, qword ptr [r13 + 0x150]
    rcx = v9023;

    // 0x142284833: mov r10, qword ptr [r13 + 0x158]
    r10 = v9093;

    // 0x14228483a: mov rcx, qword ptr [r13 + 0x170]
    rcx = v9128;

    // 0x14228487f: mov rdx, rax
    rdx = v10833;

    // 0x142284893: mov r15, rbx
    r15 = v10500;

    // 0x142284899: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9511;

    // 0x1422848ad: imul rcx, qword ptr [rbp - 0x10]
    rcx = t246;

    // 0x1422848b2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10242;

    // 0x1422848b9: add rax, rcx
    rax = t247;

    // 0x1422848c0: sub rax, r9
    rax = v10898;

    // 0x1422848cd: add rcx, rax
    rcx = t248;

    // 0x1422848e7: add rdx, r9
    rdx = v10945;

    // 0x1422848ea: sub rax, r9
    rax = v10937;

    // 0x1422848ed: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9979;

    // 0x1422848f1: imul rcx, rsi
    rcx = v10920;

    // 0x1422848f5: add rdx, rcx
    rdx = t249;

    // 0x1422848fc: sub rax, rcx
    rax = t250;

    // 0x142284909: add rbx, rax
    rbx = t251;

    // 0x142284926: mov rdi, r15
    rdi = v10855;

    // 0x142284939: imul rdx, rsi
    rdx = v11036;

    // 0x14228493d: mov r15, rsi
    r15 = v10963;

    // 0x14228494d: mov r13, rdi
    r13 = v11024;

    // 0x142284981: imul rsi, r12
    rsi = v11079;

    // 0x142284996: mov rax, r10
    rax = v10755;

    // 0x142284999: xor rax, rdx
    rax = v11147;

    // 0x1422849a0: mov rcx, rax
    rcx = v11158;

    // 0x1422849a7: mov rdi, rax
    rdi = v11158;

    // 0x1422849b4: mov r8, rdi
    r8 = v11187;

    // 0x1422849c1: mov rdi, r10
    rdi = v10755;

    // 0x1422849c4: xor rdi, rax
    rdi = v11196;

    // 0x1422849cb: mov rcx, rdi
    rcx = v11207;

    // 0x1422849d2: mov rsi, rdi
    rsi = v11207;

    // 0x1422849f1: mov rdx, r10
    rdx = v10755;

    // 0x1422849f4: xor rdx, rax
    rdx = v11251;

    // 0x1422849fb: mov rcx, rdx
    rcx = v11262;

    // 0x142284a02: mov rdi, rdx
    rdi = v11262;

    // 0x142284a2d: mov rdx, r10
    rdx = v10755;

    // 0x142284a37: xor rdx, rax
    rdx = v11318;

    // 0x142284a3e: mov rcx, rdx
    rcx = v11340;

    // 0x142284a45: mov rdi, rdx
    rdi = v11340;

    // 0x142284a66: imul rbx, r12
    rbx = v10998;

    // 0x142284aa0: mov rdi, r10
    rdi = v10755;

    // 0x142284aa3: xor rdi, rax
    rdi = v11466;

    // 0x142284aaa: mov rcx, rdi
    rcx = v11477;

    // 0x142284ab1: mov r9, rdi
    r9 = v11477;

    // 0x142284ac5: mov r10, qword ptr [rbp - 0x28]
    r10 = v10135;

    // 0x142284b05: mov rcx, r11
    rcx = v11575;

    // 0x142284b0c: mov rdi, r11
    rdi = v11575;

    // 0x142284b2b: sub rdi, rdx
    rdi = v11633;

    // 0x142284b45: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9488;

    // 0x142284b4c: xor rdi, rax
    rdi = t252;

    // 0x142284b4f: imul rdi, rax
    rdi = t253;

    // 0x142284b53: mov rcx, rdi
    rcx = v11673;

    // 0x142284b56: shr rcx, 0x3c
    rcx = t254;

    // 0x142284b5a: mov r8, rdi
    r8 = v11673;

    // 0x142284b5d: shr r8, 0x20
    r8 = t255;

    // 0x142284b61: shr r8, cl
    r8 = t256;

    // 0x142284b6c: add r14, rdx
    r14 = v11640;

    // 0x142284b6f: xor r8, rdi
    r8 = t257;

    // 0x142284b72: imul r8, rax
    r8 = t258;

    // 0x142284b80: mov r9, qword ptr [rbp - 0xa0]
    r9 = v10703;

    // 0x142284b87: mov rdi, r9
    rdi = v11727;

    // 0x142284b8a: xor rdi, rax
    rdi = t259;

    // 0x142284b8d: imul rdi, rax
    rdi = t260;

    // 0x142284b91: mov rcx, rdi
    rcx = v11738;

    // 0x142284b94: shr rcx, 0x3c
    rcx = t261;

    // 0x142284b98: mov rdx, rdi
    rdx = v11738;

    // 0x142284b9b: shr rdx, 0x20
    rdx = t262;

    // 0x142284b9f: shr rdx, cl
    rdx = t263;

    // 0x142284ba2: xor r8, qword ptr [rbp - 8]
    r8 = t264;

    // 0x142284ba6: mov r10, r8
    r10 = v11767;

    // 0x142284bad: xor rdx, rdi
    rdx = t265;

    // 0x142284bb0: imul rdx, rax
    rdx = t266;

    // 0x142284bbe: mov rdi, r9
    rdi = v11727;

    // 0x142284bc1: mov rsi, r9
    rsi = v11727;

    // 0x142284bc4: xor rdi, rax
    rdi = t267;

    // 0x142284bc7: imul rdi, rax
    rdi = t268;

    // 0x142284bcb: mov rcx, rdi
    rcx = v11811;

    // 0x142284bce: shr rcx, 0x3c
    rcx = t269;

    // 0x142284bd2: mov r8, rdi
    r8 = v11811;

    // 0x142284bd5: shr r8, 0x20
    r8 = t270;

    // 0x142284bd9: shr r8, cl
    r8 = t271;

    // 0x142284bdc: xor r8, rdi
    r8 = t272;

    // 0x142284bdf: imul r8, rax
    r8 = t273;

    // 0x142284be3: xor r8, rdx
    r8 = t274;

    // 0x142284bf0: xor rax, r8
    rax = t275;

    // 0x142284bfd: xor r9, r8
    r9 = t276;

    // 0x142284c00: imul r9, r8
    r9 = t277;

    // 0x142284c04: mov rcx, r9
    rcx = v11876;

    // 0x142284c07: shr rcx, 0x3c
    rcx = t278;

    // 0x142284c0b: mov rdi, r9
    rdi = v11876;

    // 0x142284c0e: shr rdi, 0x20
    rdi = t279;

    // 0x142284c12: shr rdi, cl
    rdi = t280;

    // 0x142284c15: xor rdi, r9
    rdi = t281;

    // 0x142284c18: imul rdi, r8
    rdi = t282;

    // 0x142284c1c: xor rdi, rdx
    rdi = t283;

    // 0x142284c29: mov r9, rsi
    r9 = v11802;

    // 0x142284c2c: xor r9, r8
    r9 = t284;

    // 0x142284c2f: imul r9, r8
    r9 = t285;

    // 0x142284c33: mov rcx, r9
    rcx = v11934;

    // 0x142284c36: shr rcx, 0x3c
    rcx = t286;

    // 0x142284c3a: mov r11, r9
    r11 = v11934;

    // 0x142284c3d: shr r11, 0x20
    r11 = t287;

    // 0x142284c41: shr r11, cl
    r11 = t288;

    // 0x142284c4e: xor rcx, rdi
    rcx = t289;

    // 0x142284c51: or rcx, rax
    rcx = t290;

    // 0x142284c54: xor r11, r9
    r11 = t291;

    // 0x142284c57: imul r11, r8
    r11 = t292;

    // 0x142284c5b: xor r11, rdx
    r11 = t293;

    // 0x142284c68: xor rax, r11
    rax = t294;

    // 0x142284c6b: mov r8, r15
    r8 = v11048;

    // 0x142284c74: mov r15, r13
    r15 = v11059;

    // 0x142284c81: sub r9, r14
    r9 = v12019;

    // 0x142284c8b: imul r9, rdi
    r9 = v12021;

    // 0x142284c8f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9876;

    // 0x142284c93: and edi, r8d
    rdi = t295;

    // 0x142284c9a: mov r11, r8
    r11 = v12006;

    // 0x142284c9d: mov rbx, r10
    rbx = v11774;

    // 0x142284ca0: sub rbx, r14
    rbx = v12069;

    // 0x142284ca3: sub rbx, r9
    rbx = t296;

    // 0x142284cb0: add rbx, r8
    rbx = t297;

    // 0x142284cb3: imul rbx, rdi
    rbx = t298;

    // 0x142284cb7: or rax, rcx
    rax = t299;

    // 0x142284cbf: sete al
    rax = t300;

    // 0x142284cc2: and eax, r11d
    rax = t301;

    // 0x142284cc5: mov r8, rax
    r8 = v12113;

    // 0x142284cd6: mov rdi, rsi
    rdi = v11802;

    // 0x142284cd9: xor rdi, rax
    rdi = t302;

    // 0x142284cdc: imul rdi, rax
    rdi = t303;

    // 0x142284ce0: mov rcx, rdi
    rcx = v12144;

    // 0x142284ce3: shr rcx, 0x3c
    rcx = t304;

    // 0x142284ce7: mov r11, rdi
    r11 = v12144;

    // 0x142284cea: shr r11, 0x20
    r11 = t305;

    // 0x142284cee: shr r11, cl
    r11 = t306;

    // 0x142284cf1: xor r11, rdi
    r11 = t307;

    // 0x142284cf4: imul r11, rax
    r11 = t308;

    // 0x142284cf8: xor r11, rdx
    r11 = t309;

    // 0x142284cfb: sub r11, r14
    r11 = v12184;

    // 0x142284cfe: mov rax, r9
    rax = v12042;

    // 0x142284d08: sub r11, r9
    r11 = t310;

    // 0x142284d0b: sub r11, rbx
    r11 = t311;

    // 0x142284d18: add r9, r11
    r9 = t312;

    // 0x142284d1b: imul r9, r8
    r9 = t313;

    // 0x142284d1f: lea rcx, [rax + rbx]
    rcx = t314;

    // 0x142284d2a: lea rdi, [rcx + r14]
    rdi = v12242;

    // 0x142284d2e: add rdi, r9
    rdi = t315;

    // 0x142284d3b: mov r13, qword ptr [rbp - 0x50]
    r13 = v10677;

    // 0x142284d3f: mov r12, r13
    r12 = v12267;

    // 0x142284d49: mov rcx, r12
    rcx = v12278;

    // 0x142284d50: mov rax, r12
    rax = v12278;

    // 0x142284d64: sub r8, rdi
    r8 = t316;

    // 0x142284d78: mov r12, r13
    r12 = v12267;

    // 0x142284d82: mov rcx, r12
    rcx = v12339;

    // 0x142284d89: mov rdi, r12
    rdi = v12339;

    // 0x142284da7: mov r10, r13
    r10 = v12267;

    // 0x142284db1: mov rcx, r10
    rcx = v12397;

    // 0x142284db8: mov r12, r10
    r12 = v12397;

    // 0x142284df3: mov r11, r13
    r11 = v12267;

    // 0x142284dfd: mov rcx, r11
    rcx = v12480;

    // 0x142284e04: mov r12, r11
    r12 = v12480;

    // 0x142284e25: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10556;

    // 0x142284e3a: imul r8, rdx
    r8 = v12309;

    // 0x142284e4b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10526;

    // 0x142284e53: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10541;

    // 0x142284e77: mov rcx, r13
    rcx = v12610;

    // 0x142284e7a: mov rdx, r13
    rdx = v12610;

    // 0x142284e81: mov r11, r13
    r11 = v12610;

    // 0x142284e8b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10969;

    // 0x142284e8f: mov r13, qword ptr [rbp - 0x58]
    r13 = v11128;

    // 0x142284e93: mov r15, qword ptr [rbp - 0xe8]
    r15 = v11396;

    // 0x142284eab: sub r11, r14
    r11 = v12676;

    // 0x142284eb5: sub r11, rbx
    r11 = t317;

    // 0x142284eb8: sub r11, r9
    r11 = t318;

    // 0x142284ebb: sub r11, r8
    r11 = t319;

    // 0x142284ec8: add rax, r11
    rax = t320;

    // 0x142284ecb: add r14, qword ptr [rbp - 0xc0]
    r14 = v10638;

    // 0x142284ed2: add r14, qword ptr [rbp - 0xd8]
    r14 = t321;

    // 0x142284ed9: add r14, r9
    r14 = t322;

    // 0x142284edc: add r14, r8
    r14 = t323;

    // 0x142284ee9: add rcx, r14
    rcx = t324;

    // 0x142284ef0: add rcx, rax
    rcx = v12767;

    // 0x142284f01: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10651;

    // 0x142284f05: imul r9, rcx
    r9 = t325;

    // 0x142284f13: mov rsi, rcx
    rsi = v12800;

    // 0x142284f16: imul rsi, rax
    rsi = t326;

    // 0x142284f1d: imul rax, rcx
    rax = t327;

    // 0x142284f2b: mov r15, qword ptr [rbp - 0x80]
    r15 = v9490;

    // 0x142284f47: mov r8, qword ptr [rbp - 0x88]
    r8 = v10833;

    // 0x142284f4e: or r8, qword ptr [rbp - 0x28]
    r8 = v11604;

    // 0x142284f52: lea rdx, [rcx + rsi]
    rdx = t328;

    // 0x142284f5a: mov r14, r8
    r14 = v12870;

    // 0x142284f61: mov r10, rsi
    r10 = v12810;

    // 0x142284f64: sub r10, rdx
    r10 = v12896;

    // 0x142284f67: add r10, qword ptr [rbp - 0x40]
    r10 = t329;

    // 0x142284f6b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v12029;

    // 0x142284f6f: imul r10, rbx
    r10 = v12906;

    // 0x142284f7c: mov r11, rdi
    r11 = v12582;

    // 0x142284f82: lea rcx, [rdx + r10]
    rcx = v12916;

    // 0x142284f86: sub rsi, rcx
    rsi = t330;

    // 0x142284f89: add rsi, r11
    rsi = v12948;

    // 0x142284f8c: add rdx, r9
    rdx = v12802;

    // 0x142284f8f: add rdx, r10
    rdx = t331;

    // 0x142284f92: sub rax, rcx
    rax = t332;

    // 0x142284f95: neg rcx
    rcx = t333;

    // 0x142284f98: mov r10, qword ptr [rbp - 0x10]
    r10 = v12049;

    // 0x142284f9c: imul rcx, r10
    rcx = t334;

    // 0x142284fa0: sub rax, rcx
    rax = t335;

    // 0x142284fa3: sub rsi, rcx
    rsi = t336;

    // 0x142284fa6: add rdx, rcx
    rdx = t337;

    // 0x142284fa9: mov rcx, rax
    rcx = v13002;

    // 0x142284fac: mov r11, qword ptr [rbp - 8]
    r11 = v12113;

    // 0x142284fb0: imul rcx, r11
    rcx = t338;

    // 0x142284fb4: sub rsi, rcx
    rsi = t339;

    // 0x142284fb7: sub rax, rcx
    rax = t340;

    // 0x142284fba: add rdx, rcx
    rdx = t341;

    // 0x142284fbd: mov r8, qword ptr [rbp - 0x20]
    r8 = v12547;

    // 0x142284fc1: imul rsi, r8
    rsi = v13034;

    // 0x142284fc5: sub rax, rsi
    rax = t342;

    // 0x142284fc8: add rdx, rsi
    rdx = t343;

    // 0x142284fcf: add rdx, rax
    rdx = v13072;

    // 0x142284fdf: mov r9, qword ptr [rbp - 0x68]
    r9 = v10664;

    // 0x142284fe3: sub rax, r9
    rax = t344;

    // 0x142284ff0: add rcx, rax
    rcx = t345;

    // 0x142285004: mov r13, r15
    r13 = v12827;

    // 0x142285007: mov rax, r9
    rax = v13101;

    // 0x14228500a: add rax, rcx
    rax = v13136;

    // 0x14228500d: sub rsi, rax
    rsi = t346;

    // 0x142285010: mov r9, rax
    r9 = v13138;

    // 0x14228501d: add rax, rsi
    rax = t347;

    // 0x142285020: imul rax, rbx
    rax = v13158;

    // 0x142285024: add rcx, rax
    rcx = v13166;

    // 0x142285027: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10742;

    // 0x14228502e: sub rsi, r9
    rsi = t348;

    // 0x142285031: sub rsi, rax
    rsi = t349;

    // 0x142285034: add rax, r9
    rax = t350;

    // 0x142285037: mov rbx, r10
    rbx = v12996;

    // 0x14228503a: or rbx, r11
    rbx = t351;

    // 0x142285041: neg rcx
    rcx = t352;

    // 0x142285044: mov r9, rcx
    r9 = v13224;

    // 0x142285047: imul r9, rbx
    r9 = t353;

    // 0x14228504b: sub rsi, r9
    rsi = t354;

    // 0x14228504e: sub rcx, r9
    rcx = t355;

    // 0x142285051: add rax, r9
    rax = t356;

    // 0x142285054: imul rsi, r8
    rsi = v13238;

    // 0x142285058: sub rcx, rsi
    rcx = t357;

    // 0x14228505b: add rax, rsi
    rax = t358;

    // 0x14228505e: mov r15, r12
    r15 = v12658;

    // 0x142285065: add rax, rcx
    rax = v13274;

    // 0x142285068: mov r10, r12
    r10 = v12658;

    // 0x14228506b: or r10, r8
    r10 = v13058;

    // 0x14228507c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10690;

    // 0x142285080: imul rcx, rsi
    rcx = t359;

    // 0x142285084: imul rcx, r10
    rcx = v13320;

    // 0x142285088: add rcx, rsi
    rcx = t360;

    // 0x14228508b: mov rsi, rdi
    rsi = v12582;

    // 0x14228508e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v10703;

    // 0x142285095: or rsi, r8
    rsi = v13338;

    // 0x142285098: lea r9, [rdi + r8]
    r9 = v13338;

    // 0x14228509c: mov r10, r9
    r10 = v13347;

    // 0x1422850ac: mov r11, r8
    r11 = v13338;

    // 0x1422850af: and r11, rsi
    r11 = t361;

    // 0x1422850b2: and r10, rsi
    r10 = t362;

    // 0x1422850b5: mov rbx, r8
    rbx = v13338;

    // 0x1422850b8: mov r14, r8
    r14 = v13338;

    // 0x1422850bb: shr rbx, 0x2a
    rbx = t363;

    // 0x1422850c6: or r12d, ebx
    r12 = t364;

    // 0x1422850cc: adc edi, ebx
    rdi = t365;

    // 0x1422850d4: sbb edi, r12d
    rdi = t366;

    // 0x1422850d7: shl rdi, 0x2a
    rdi = t367;

    // 0x1422850db: or rdi, r9
    rdi = v13446;

    // 0x1422850de: sub r14, rdi
    r14 = t368;

    // 0x1422850ee: mov r8, qword ptr [rbp - 0x128]
    r8 = v9930;

    // 0x1422850f5: or r8, r13
    r8 = v13474;

    // 0x1422850f8: or r8, r15
    r8 = v13282;

    // 0x142285103: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9853;

    // 0x14228510a: or rsi, qword ptr [rbp - 0x140]
    rsi = t369;

    // 0x142285111: add r8, rdi
    r8 = v13453;

    // 0x142285122: mov r12, qword ptr [rbp - 0x108]
    r12 = v10716;

    // 0x142285129: imul r11, r12
    r11 = t370;

    // 0x14228512d: or rsi, qword ptr [rbp - 0x148]
    rsi = t371;

    // 0x142285134: setne bl
    rbx = t372;

    // 0x142285137: mov r14, qword ptr [rbp - 0x130]
    r14 = v10004;

    // 0x142285141: or sil, bl
    rsi = t373;

    // 0x142285144: mov r9, qword ptr [rbp - 0x18]
    r9 = v12029;

    // 0x14228514e: movzx esi, sil
    rsi = t374;

    // 0x142285152: and esi, ebx
    rsi = t375;

    // 0x142285154: or esi, dword ptr [rbp - 8]
    rsi = t376;

    // 0x142285157: imul rsi, r12
    rsi = t377;

    // 0x142285165: mov r9, rsi
    r9 = v13590;

    // 0x142285168: imul r9, rbx
    r9 = t378;

    // 0x14228516c: add r9, r11
    r9 = t379;

    // 0x14228516f: imul rsi, r10
    rsi = t380;

    // 0x142285177: imul r10, r12
    r10 = t381;

    // 0x14228517b: add r10, rdi
    r10 = t382;

    // 0x14228517e: imul r12, rbx
    r12 = t383;

    // 0x142285182: add r10, rsi
    r10 = t384;

    // 0x142285185: add r12, rsi
    r12 = t385;

    // 0x142285188: mov rsi, r12
    rsi = v13640;

    // 0x14228518b: imul r10, qword ptr [rbp - 0x20]
    r10 = v13632;

    // 0x142285190: add r9, r10
    r9 = t386;

    // 0x142285193: sub rsi, r10
    rsi = t387;

    // 0x14228519a: add rsi, r9
    rsi = v13654;

    // 0x14228519d: mov r9, rsi
    r9 = v13674;

    // 0x1422851a0: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9488;

    // 0x1422851a7: sub rsi, qword ptr [rbp - 0xb8]
    rsi = t388;

    // 0x1422851b4: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v11546;

    // 0x1422851c9: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10811;

    // 0x1422851d7: mov r15, qword ptr [rbp - 0xa8]
    r15 = v9484;

    // 0x1422851de: mov r10, qword ptr [rbp - 0x48]
    r10 = v12779;

    // 0x142285206: or r13, r14
    r13 = v13548;

    // 0x142285209: mov rax, qword ptr [rbp - 0x150]
    rax = v9614;

    // 0x14228522b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9490;

    // 0x14228523f: xor r10, qword ptr [rbp - 0xb0]
    r10 = v13858;

    // 0x142285246: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10757;

    // 0x14228524d: sub r10, rcx
    r10 = t389;

    // 0x14228526f: add rcx, r10
    rcx = v13873;

    // 0x142285272: mov rdx, rcx
    rdx = v13906;

    // 0x142285286: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11604;

    // 0x14228528e: mov rax, qword ptr [rbp - 0xc8]
    rax = v10154;

    // 0x142285295: add rdi, rax
    rdi = v13935;

    // 0x142285298: sub rax, rdx
    rax = t390;

    // 0x14228529b: add rsi, rax
    rsi = t391;

    // 0x1422852b6: add rbx, r9
    rbx = v13967;

    // 0x1422852c1: mov rax, qword ptr [rbp - 8]
    rax = v12113;

    // 0x1422852c5: or r13, rax
    r13 = v13981;

    // 0x1422852c8: mov r8, qword ptr [rbp - 0x58]
    r8 = v13298;

    // 0x1422852cc: or r13, r8
    r13 = t392;

    // 0x1422852cf: or r8, rax
    r8 = t393;

    // 0x1422852d2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12029;

    // 0x1422852d6: imul r14, rcx
    r14 = v13837;

    // 0x1422852da: imul rsi, rcx
    rsi = v13953;

    // 0x1422852de: sub r9, rbx
    r9 = v13963;

    // 0x1422852eb: add r11, r9
    r11 = v14024;

    // 0x1422852ee: imul r11, rcx
    r11 = v14026;

    // 0x1422852f2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12049;

    // 0x1422852f6: or rcx, rdx
    rcx = t394;

    // 0x1422852f9: or rcx, r8
    rcx = t395;

    // 0x1422852fc: or rcx, r12
    rcx = t396;

    // 0x1422852ff: imul rcx, qword ptr [rbp - 0x40]
    rcx = t397;

    // 0x142285304: add rcx, qword ptr [rbp - 0xb8]
    rcx = t398;

    // 0x142285312: mov rax, qword ptr [rbp - 0x90]
    rax = v9488;

    // 0x142285319: mov rcx, qword ptr [rbp - 0x158]
    rcx = v10729;

    // 0x142285320: sub rcx, rax
    rcx = t399;

    // 0x142285323: or r13, rdx
    r13 = t400;

    // 0x142285326: imul r13, rcx
    r13 = t401;

    // 0x14228532a: add r13, rax
    r13 = t402;

    // 0x14228533e: mov r12, rax
    r12 = v14084;

    // 0x142285341: xor r12, r15
    r12 = t403;

    // 0x142285344: imul r12, r15
    r12 = t404;

    // 0x142285348: mov rcx, r12
    rcx = v14137;

    // 0x14228534b: shr rcx, 0x3c
    rcx = t405;

    // 0x14228534f: mov r13, r12
    r13 = v14137;

    // 0x142285352: shr r13, 0x20
    r13 = t406;

    // 0x142285356: shr r13, cl
    r13 = t407;

    // 0x142285359: xor r13, r12
    r13 = t408;

    // 0x142285366: xor rax, r12
    rax = t409;

    // 0x142285369: imul rax, r12
    rax = t410;

    // 0x14228536d: mov rcx, rax
    rcx = v14182;

    // 0x142285370: mov rdx, rax
    rdx = v14182;

    // 0x142285373: shr rcx, 0x3c
    rcx = t411;

    // 0x142285377: shr rax, 0x20
    rax = t412;

    // 0x14228537b: shr rax, cl
    rax = t413;

    // 0x14228537e: imul r13, r15
    r13 = t414;

    // 0x142285382: xor rax, rdx
    rax = t415;

    // 0x142285385: imul rax, r12
    rax = t416;

    // 0x142285389: xor rax, r13
    rax = t417;

    // 0x142285396: xor rcx, rax
    rcx = t418;

    // 0x1422853a3: imul rax, rcx
    rax = t419;

    // 0x1422853a7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12829;

    // 0x1422853ae: sub rax, rcx
    rax = t420;

    // 0x1422853b1: mov rdx, rcx
    rdx = v14250;

    // 0x1422853be: add rcx, rax
    rcx = t421;

    // 0x1422853c1: mov rax, qword ptr [rbp - 0x120]
    rax = v10755;

    // 0x1422853cb: mov r15, qword ptr [rbp - 0x10]
    r15 = v12049;

    // 0x1422853cf: imul rcx, r15
    rcx = t422;

    // 0x1422853d3: sub rax, rcx
    rax = t423;

    // 0x1422853d6: mov rdx, rax
    rdx = v14294;

    // 0x1422853e3: add rax, rdx
    rax = t424;

    // 0x1422853e6: imul rax, r8
    rax = t425;

    // 0x1422853ee: add r14, rcx
    r14 = t426;

    // 0x1422853f1: add r14, rax
    r14 = t427;

    // 0x1422853f4: mov r12, qword ptr [rbp - 0xa8]
    r12 = v9484;

    // 0x142285403: add r10, rsi
    r10 = v14012;

    // 0x142285406: mov rax, qword ptr [rbp - 0x98]
    rax = v13906;

    // 0x14228540d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12586;

    // 0x142285414: sub rcx, rax
    rcx = t428;

    // 0x142285417: sub rcx, rsi
    rcx = t429;

    // 0x14228541a: add rsi, rax
    rsi = t430;

    // 0x14228541d: neg r10
    r10 = t431;

    // 0x142285420: mov rax, qword ptr [rbp - 0x68]
    rax = v13206;

    // 0x142285424: imul rax, r10
    rax = t432;

    // 0x142285428: sub rcx, rax
    rcx = t433;

    // 0x14228542b: sub r10, rax
    r10 = t434;

    // 0x14228542e: add rsi, rax
    rsi = t435;

    // 0x142285431: mov r14, qword ptr [rbp - 0x20]
    r14 = v12547;

    // 0x142285435: imul rcx, r14
    rcx = v14405;

    // 0x142285439: sub r10, rcx
    r10 = t436;

    // 0x14228543c: add rsi, rcx
    rsi = t437;

    // 0x14228543f: mov r8, qword ptr [rbp - 0x50]
    r8 = v13282;

    // 0x142285447: add rsi, r10
    rsi = v14443;

    // 0x142285465: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11767;

    // 0x142285469: sub rdx, rax
    rdx = v14490;

    // 0x142285476: add rdx, rcx
    rdx = t438;

    // 0x142285479: add rax, qword ptr [rbp - 0xc0]
    rax = v10638;

    // 0x14228548a: add rcx, rax
    rcx = t439;

    // 0x14228548d: mov rax, r15
    rax = v14288;

    // 0x142285490: imul rdx, r15
    rdx = t440;

    // 0x142285494: add rcx, rdx
    rcx = t441;

    // 0x1422854a2: imul rax, r9
    rax = t442;

    // 0x1422854a6: sub r9, rax
    r9 = t443;

    // 0x1422854a9: mov rsi, rax
    rsi = v14561;

    // 0x1422854b6: add rax, r9
    rax = t444;

    // 0x1422854b9: imul rax, qword ptr [rbp - 8]
    rax = t445;

    // 0x1422854be: sub r9, rax
    r9 = t446;

    // 0x1422854cb: add rcx, r9
    rcx = t447;

    // 0x1422854ce: imul rcx, r14
    rcx = v14599;

    // 0x1422854d2: sub r9, rcx
    r9 = t448;

    // 0x1422854df: add rdx, r9
    rdx = t449;

    // 0x1422854e6: add rdi, rbx
    rdi = v13937;

    // 0x1422854ec: add rdi, rsi
    rdi = t450;

    // 0x1422854ef: add rdi, rax
    rdi = t451;

    // 0x1422854f2: add rdi, rcx
    rdi = t452;

    // 0x1422854f5: add rdi, rdx
    rdi = v14665;

    // 0x142285502: add rax, rdi
    rax = t453;

    // 0x142285505: add rax, qword ptr [rbp - 0x48]
    rax = t454;

    // 0x142285510: pop rbp
    rbp = v9457;

    // 0x1403a4208: mov rsp, r12
    rsp = v14342;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13084;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13288;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7874;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13328;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13521;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13682;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14065;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14107;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8988;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9023;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14334;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14457;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14731;

    // 0x14014ff7b: mov rax, rcx
    rax = v14725;

    // 0x14014ff88: mov r10, rsi
    r10 = v14859;

    // 0x14014ff8b: imul r10, r8
    r10 = t455;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14867;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t456;

    // 0x14014ff96: mov rcx, r10
    rcx = v14867;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t457;

    // 0x14014ff9d: shr rbx, cl
    rbx = t458;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14781;

    // 0x14014ffa3: xor rbx, r10
    rbx = t459;

    // 0x14014ffa6: imul rbx, r8
    rbx = t460;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t461;

    // 0x14014ffad: shl rax, 0x30
    rax = t462;

    // 0x14014ffb1: or rax, r9
    rax = t463;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t464;

    // 0x14014ffc9: neg rcx
    rcx = t465;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t466;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t467;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t468;

    // 0x14014fff8: imul rdx, rbx
    rdx = t469;

    // 0x140150003: sub r9, rdx
    r9 = t470;

    // 0x140150006: mov rdx, rax
    rdx = v14923;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t471;
    *(uint8_t*)0x7fff001fee4e = t472;
    *(uint8_t*)0x7fff001fee4d = t473;
    *(uint8_t*)0x7fff001fee4c = t474;
    *(uint8_t*)0x7fff001fee4b = t475;
    *(uint8_t*)0x7fff001fee4a = t476;
    *(uint8_t*)0x7fff001fee49 = t477;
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
    *(uint8_t*)0x7fff001fee77 = t478;
    *(uint8_t*)0x7fff001fee76 = t479;
    *(uint8_t*)0x7fff001fee75 = t480;
    *(uint8_t*)0x7fff001fee74 = t481;
    *(uint8_t*)0x7fff001fee73 = t482;
    *(uint8_t*)0x7fff001fee72 = t483;
    *(uint8_t*)0x7fff001fee71 = t484;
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
    *(uint8_t*)0x7fff001fee97 = t485;
    *(uint8_t*)0x7fff001fee96 = t486;
    *(uint8_t*)0x7fff001fee95 = t487;
    *(uint8_t*)0x7fff001fee94 = t488;
    *(uint8_t*)0x7fff001fee93 = t489;
    *(uint8_t*)0x7fff001fee92 = t490;
    *(uint8_t*)0x7fff001fee91 = t491;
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
    *(uint8_t*)0x7fff001feecf = t492;
    *(uint8_t*)0x7fff001feece = t493;
    *(uint8_t*)0x7fff001feecd = t494;
    *(uint8_t*)0x7fff001feecc = t495;
    *(uint8_t*)0x7fff001feecb = t496;
    *(uint8_t*)0x7fff001feeca = t497;
    *(uint8_t*)0x7fff001feec9 = t498;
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
    *(uint8_t*)0x7fff001fee27 = t499;
    *(uint8_t*)0x7fff001fee26 = t500;
    *(uint8_t*)0x7fff001fee25 = t501;
    *(uint8_t*)0x7fff001fee24 = t502;
    *(uint8_t*)0x7fff001fee23 = t503;
    *(uint8_t*)0x7fff001fee22 = t504;
    *(uint8_t*)0x7fff001fee21 = t505;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t506;
    *(uint8_t*)0x7fff001fef2e = t507;
    *(uint8_t*)0x7fff001fef2d = t508;
    *(uint8_t*)0x7fff001fef2c = t509;
    *(uint8_t*)0x7fff001fef2b = t510;
    *(uint8_t*)0x7fff001fef2a = t511;
    *(uint8_t*)0x7fff001fef29 = t512;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t513;
    *(uint8_t*)0x7fff001fef3e = t514;
    *(uint8_t*)0x7fff001fef3d = t515;
    *(uint8_t*)0x7fff001fef3c = t516;
    *(uint8_t*)0x7fff001fef3b = t517;
    *(uint8_t*)0x7fff001fef3a = t518;
    *(uint8_t*)0x7fff001fef39 = t519;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t520;
    *(uint8_t*)0x7fff001fef46 = t521;
    *(uint8_t*)0x7fff001fef45 = t522;
    *(uint8_t*)0x7fff001fef44 = t523;
    *(uint8_t*)0x7fff001fef43 = t524;
    *(uint8_t*)0x7fff001fef42 = t525;
    *(uint8_t*)0x7fff001fef41 = t526;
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
    *(uint8_t*)0x7fff001fef67 = t527;
    *(uint8_t*)0x7fff001fef66 = t528;
    *(uint8_t*)0x7fff001fef65 = t529;
    *(uint8_t*)0x7fff001fef64 = t530;
    *(uint8_t*)0x7fff001fef63 = t531;
    *(uint8_t*)0x7fff001fef62 = t532;
    *(uint8_t*)0x7fff001fef61 = t533;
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
    *(uint8_t*)0x7fff001fef97 = t534;
    *(uint8_t*)0x7fff001fef96 = t535;
    *(uint8_t*)0x7fff001fef95 = t536;
    *(uint8_t*)0x7fff001fef94 = t537;
    *(uint8_t*)0x7fff001fef93 = t538;
    *(uint8_t*)0x7fff001fef92 = t539;
    *(uint8_t*)0x7fff001fef91 = t540;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t541;
    *(uint8_t*)0x7fff001fef9e = t542;
    *(uint8_t*)0x7fff001fef9d = t543;
    *(uint8_t*)0x7fff001fef9c = t544;
    *(uint8_t*)0x7fff001fef9b = t545;
    *(uint8_t*)0x7fff001fef9a = t546;
    *(uint8_t*)0x7fff001fef99 = t547;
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
    *(uint8_t*)0x7fff001fefb7 = t548;
    *(uint8_t*)0x7fff001fefb6 = t549;
    *(uint8_t*)0x7fff001fefb5 = t550;
    *(uint8_t*)0x7fff001fefb4 = t551;
    *(uint8_t*)0x7fff001fefb3 = t552;
    *(uint8_t*)0x7fff001fefb2 = t553;
    *(uint8_t*)0x7fff001fefb1 = t554;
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

    // 0x14038f86e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140181e7a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140181e8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f3e5f0: push rbp
    *(uint8_t*)0x7fff001fee37 = t527;
    *(uint8_t*)0x7fff001fee36 = t528;
    *(uint8_t*)0x7fff001fee35 = t529;
    *(uint8_t*)0x7fff001fee34 = t530;
    *(uint8_t*)0x7fff001fee33 = t531;
    *(uint8_t*)0x7fff001fee32 = t532;
    *(uint8_t*)0x7fff001fee31 = t533;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f3e60b: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v2794;

    // 0x141f3e6b4: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v2964;

    // 0x141f3e6c1: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x141f3e6d7: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v2895;

    // 0x141f3e6fd: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2933;

    // 0x141f3e713: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3086;

    // 0x141f3e720: mov dword ptr [rbp - 0xf4], ecx
    *(uint32_t*)0x7fff001fed3c = 0x1;

    // 0x141f3e765: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3e770: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3194;

    // 0x141f3e79c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xef017d9fd3bedd5c;

    // 0x141f3e7a6: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3245;

    // 0x141f3e7b7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x23a8bdfbd733ecfc;

    // 0x141f3e7be: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v3277;

    // 0x141f3e7cf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x23a8bdfbd733ecfb;

    // 0x141f3e80b: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3375;

    // 0x141f3e817: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t555;
    *(uint8_t*)0x7fff001fec96 = t556;
    *(uint8_t*)0x7fff001fec95 = t557;
    *(uint8_t*)0x7fff001fec94 = t558;
    *(uint8_t*)0x7fff001fec93 = t559;
    *(uint8_t*)0x7fff001fec92 = t560;
    *(uint8_t*)0x7fff001fec91 = t561;
    *(uint64_t*)0x7fff001fec90 = v3388;

    // 0x141f3e828: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t562;
    *(uint8_t*)0x7fff001fede6 = t563;
    *(uint8_t*)0x7fff001fede5 = t564;
    *(uint8_t*)0x7fff001fede4 = t565;
    *(uint8_t*)0x7fff001fede3 = t566;
    *(uint8_t*)0x7fff001fede2 = t567;
    *(uint8_t*)0x7fff001fede1 = t568;
    *(uint64_t*)0x7fff001fede0 = v3403;

    // 0x141f3e834: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t569;
    *(uint8_t*)0x7fff001fed6e = t570;
    *(uint8_t*)0x7fff001fed6d = t571;
    *(uint8_t*)0x7fff001fed6c = t572;
    *(uint8_t*)0x7fff001fed6b = t573;
    *(uint8_t*)0x7fff001fed6a = t574;
    *(uint8_t*)0x7fff001fed69 = t575;
    *(uint64_t*)0x7fff001fed68 = v3416;

    // 0x141f3e843: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v3429;

    // 0x141f3e852: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3442;

    // 0x141f3e861: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3455;

    // 0x141f3e878: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t576;
    *(uint8_t*)0x7fff001fec76 = t577;
    *(uint8_t*)0x7fff001fec75 = t578;
    *(uint8_t*)0x7fff001fec74 = t579;
    *(uint8_t*)0x7fff001fec73 = t580;
    *(uint8_t*)0x7fff001fec72 = t581;
    *(uint8_t*)0x7fff001fec71 = t582;
    *(uint64_t*)0x7fff001fec70 = v3470;

    // 0x141f3e887: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t583;
    *(uint8_t*)0x7fff001fed5e = t584;
    *(uint8_t*)0x7fff001fed5d = t585;
    *(uint8_t*)0x7fff001fed5c = t586;
    *(uint8_t*)0x7fff001fed5b = t587;
    *(uint8_t*)0x7fff001fed5a = t588;
    *(uint8_t*)0x7fff001fed59 = t589;
    *(uint64_t*)0x7fff001fed58 = v3483;

    // 0x141f3e896: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t590;
    *(uint8_t*)0x7fff001fed0e = t591;
    *(uint8_t*)0x7fff001fed0d = t592;
    *(uint8_t*)0x7fff001fed0c = t593;
    *(uint8_t*)0x7fff001fed0b = t594;
    *(uint8_t*)0x7fff001fed0a = t595;
    *(uint8_t*)0x7fff001fed09 = t596;
    *(uint64_t*)0x7fff001fed08 = v3496;

    // 0x141f3e8a5: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t597;
    *(uint8_t*)0x7fff001fec6e = t598;
    *(uint8_t*)0x7fff001fec6d = t599;
    *(uint8_t*)0x7fff001fec6c = t600;
    *(uint8_t*)0x7fff001fec6b = t601;
    *(uint8_t*)0x7fff001fec6a = t602;
    *(uint8_t*)0x7fff001fec69 = t603;
    *(uint64_t*)0x7fff001fec68 = v3509;

    // 0x141f3e8bb: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fec67 = t576;
    *(uint8_t*)0x7fff001fec66 = t577;
    *(uint8_t*)0x7fff001fec65 = t578;
    *(uint8_t*)0x7fff001fec64 = t579;
    *(uint8_t*)0x7fff001fec63 = t580;
    *(uint8_t*)0x7fff001fec62 = t581;
    *(uint8_t*)0x7fff001fec61 = t582;
    *(uint64_t*)0x7fff001fec60 = v3470;

    // 0x141f3e8fe: mov qword ptr [rdi + rdx], r10
    *(uint64_t*)0x7fff001fec60 = v3401;

    // 0x141f3e91c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3630;

    // 0x141f3e923: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t604;
    *(uint8_t*)0x7fff001fedfe = t605;
    *(uint8_t*)0x7fff001fedfd = t606;
    *(uint8_t*)0x7fff001fedfc = t607;
    *(uint8_t*)0x7fff001fedfb = t608;
    *(uint8_t*)0x7fff001fedfa = t609;
    *(uint8_t*)0x7fff001fedf9 = t610;
    *(uint64_t*)0x7fff001fedf8 = v3649;

    // 0x141f3e93a: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v3401;

    // 0x141f3e948: cmp edx, 8
    *(bytes<0>*)<sym> = 0x400;

    // 0x141f3e966: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x180000;

    // 0x141f3e9b8: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t611;
    *(uint8_t*)0x7fff001fedd6 = t612;
    *(uint8_t*)0x7fff001fedd5 = t613;
    *(uint8_t*)0x7fff001fedd4 = t614;
    *(uint8_t*)0x7fff001fedd3 = t615;
    *(uint8_t*)0x7fff001fedd2 = t616;
    *(uint8_t*)0x7fff001fedd1 = t617;
    *(uint64_t*)0x7fff001fedd0 = v3845;

    // 0x141f3ea03: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t618;
    *(uint8_t*)0x7fff001fee26 = t619;
    *(uint8_t*)0x7fff001fee25 = t620;
    *(uint8_t*)0x7fff001fee24 = t621;
    *(uint8_t*)0x7fff001fee23 = t622;
    *(uint8_t*)0x7fff001fee22 = t623;
    *(uint8_t*)0x7fff001fee21 = t624;
    *(uint64_t*)0x7fff001fee20 = v3938;

    // 0x141f3ea3c: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v4018;

    // 0x141f3ea5d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4048;

    // 0x141f3ea98: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4118;

    // 0x141f3eaac: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4147;

    // 0x141f3eae4: mov esi, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t625;

    // 0x141f3eaf0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t626;
    *(uint8_t*)0x7fff001fee0e = t627;
    *(uint8_t*)0x7fff001fee0d = t628;
    *(uint8_t*)0x7fff001fee0c = t629;
    *(uint8_t*)0x7fff001fee0b = t630;
    *(uint8_t*)0x7fff001fee0a = t631;
    *(uint8_t*)0x7fff001fee09 = t632;
    *(uint64_t*)0x7fff001fee08 = v4214;

    // 0x141f3eb38: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v3226;

    // 0x141f3eb63: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3310;

    // 0x141f3eb75: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4380;

    // 0x141f3ec02: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4553;

    // 0x141f3ec23: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x22;
    *(uint8_t*)0x7fff001fec9e = 0x21;
    *(uint8_t*)0x7fff001fec9d = 0x8e;
    *(uint8_t*)0x7fff001fec9c = 0x99;
    *(uint8_t*)0x7fff001fec9b = 0x97;
    *(uint8_t*)0x7fff001fec9a = 0xba;
    *(uint8_t*)0x7fff001fec99 = 0x76;
    *(uint64_t*)0x7fff001fec98 = v4583;

    // 0x141f3ec2d: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3300;

    // 0x141f3ec4b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t633;
    *(uint8_t*)0x7fff001fed16 = t634;
    *(uint8_t*)0x7fff001fed15 = t635;
    *(uint8_t*)0x7fff001fed14 = t636;
    *(uint8_t*)0x7fff001fed13 = t637;
    *(uint8_t*)0x7fff001fed12 = t638;
    *(uint8_t*)0x7fff001fed11 = t639;
    *(uint64_t*)0x7fff001fed10 = v4626;

    // 0x141f3ec7d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t640;
    *(uint8_t*)0x7fff001feda6 = t641;
    *(uint8_t*)0x7fff001feda5 = t642;
    *(uint8_t*)0x7fff001feda4 = t643;
    *(uint8_t*)0x7fff001feda3 = t644;
    *(uint8_t*)0x7fff001feda2 = t645;
    *(uint8_t*)0x7fff001feda1 = t646;
    *(uint64_t*)0x7fff001feda0 = v4684;

    // 0x141f3ecd9: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x141f3ed92: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5008;

    // 0x141f3eda2: mov qword ptr [rbp - 0x180], r8
    *(uint64_t*)0x7fff001fecb0 = v5027;

    // 0x141f3edb4: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t647;
    *(uint8_t*)0x7fff001fee26 = t648;
    *(uint8_t*)0x7fff001fee25 = t649;
    *(uint8_t*)0x7fff001fee24 = t650;
    *(uint8_t*)0x7fff001fee23 = t651;
    *(uint8_t*)0x7fff001fee22 = t652;
    *(uint8_t*)0x7fff001fee21 = t653;
    *(uint64_t*)0x7fff001fee20 = v5044;

    // 0x141f3edc2: xor qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t654;
    *(uint8_t*)0x7fff001fedee = t655;
    *(uint8_t*)0x7fff001feded = t656;
    *(uint8_t*)0x7fff001fedec = t657;
    *(uint8_t*)0x7fff001fedeb = t658;
    *(uint8_t*)0x7fff001fedea = t659;
    *(uint8_t*)0x7fff001fede9 = t660;
    *(uint64_t*)0x7fff001fede8 = t104;

    // 0x141f3edd9: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5111;

    // 0x141f3ede1: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v5126;

    // 0x141f3edfa: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t661;
    *(uint8_t*)0x7fff001fee0e = t662;
    *(uint8_t*)0x7fff001fee0d = t663;
    *(uint8_t*)0x7fff001fee0c = t664;
    *(uint8_t*)0x7fff001fee0b = t665;
    *(uint8_t*)0x7fff001fee0a = t666;
    *(uint8_t*)0x7fff001fee09 = t667;
    *(uint64_t*)0x7fff001fee08 = v5163;

    // 0x141f3ee16: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x7f;
    *(uint8_t*)0x7fff001fecc6 = 0x5d;
    *(uint8_t*)0x7fff001fecc5 = 0x3;
    *(uint8_t*)0x7fff001fecc4 = 0xe7;
    *(uint8_t*)0x7fff001fecc3 = 0xc6;
    *(uint8_t*)0x7fff001fecc2 = 0x80;
    *(uint8_t*)0x7fff001fecc1 = 0xac;
    *(uint64_t*)0x7fff001fecc0 = v5193;

    // 0x141f3ee2a: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v5214;

    // 0x141f3ee45: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x9b;
    *(uint8_t*)0x7fff001fecae = 0xcf;
    *(uint8_t*)0x7fff001fecad = 0xec;
    *(uint8_t*)0x7fff001fecac = 0x89;
    *(uint8_t*)0x7fff001fecab = 0x3a;
    *(uint8_t*)0x7fff001fecaa = 0x5d;
    *(uint8_t*)0x7fff001feca9 = 0x5;
    *(uint64_t*)0x7fff001feca8 = v5247;

    // 0x141f3ee4f: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = t668;
    *(uint8_t*)0x7fff001fecde = t669;
    *(uint8_t*)0x7fff001fecdd = t670;
    *(uint8_t*)0x7fff001fecdc = t671;
    *(uint8_t*)0x7fff001fecdb = t672;
    *(uint8_t*)0x7fff001fecda = t673;
    *(uint8_t*)0x7fff001fecd9 = t674;
    *(uint64_t*)0x7fff001fecd8 = v5266;

    // 0x141f3ee9a: cmp r12, rcx
    *(bytes<0>*)<sym> = t675;

    // 0x141f3eea5: and ecx, edx
    *(bytes<0>*)<sym> = t676;

    // 0x141f3eeaa: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t677;
    *(uint8_t*)0x7fff001fedd6 = t678;
    *(uint8_t*)0x7fff001fedd5 = t679;
    *(uint8_t*)0x7fff001fedd4 = t680;
    *(uint8_t*)0x7fff001fedd3 = t681;
    *(uint8_t*)0x7fff001fedd2 = t682;
    *(uint8_t*)0x7fff001fedd1 = t683;
    *(uint64_t*)0x7fff001fedd0 = v5376;

    // 0x141f3eee2: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0xb4;
    *(uint8_t*)0x7fff001feca6 = 0x3d;
    *(uint8_t*)0x7fff001feca5 = 0xae;
    *(uint8_t*)0x7fff001feca4 = 0x8b;
    *(uint8_t*)0x7fff001feca3 = 0x59;
    *(uint8_t*)0x7fff001feca2 = 0xf1;
    *(uint8_t*)0x7fff001feca1 = 0xd9;
    *(uint64_t*)0x7fff001feca0 = v5447;

    // 0x141f3eef8: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5477;

    // 0x141f3ef94: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5658;

    // 0x141f3efab: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcf9d83792eeb89cb;

    // 0x141f3efb4: mov dword ptr [rbp - 0xf0], esi
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x141f3eff8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa219d03f66c37d85;

    // 0x141f3f002: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5792;

    // 0x141f3f04e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc1947e971ff4c2d6;

    // 0x141f3f058: mov dword ptr [rbp - 0xec], esi
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x141f3f0a9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5997;

    // 0x141f3f12a: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t684;
    *(uint8_t*)0x7fff001fecf6 = t685;
    *(uint8_t*)0x7fff001fecf5 = t686;
    *(uint8_t*)0x7fff001fecf4 = t687;
    *(uint8_t*)0x7fff001fecf3 = t688;
    *(uint8_t*)0x7fff001fecf2 = t689;
    *(uint8_t*)0x7fff001fecf1 = t690;
    *(uint64_t*)0x7fff001fecf0 = v6063;

    // 0x141f3f134: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v6167;

    // 0x141f3f142: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v6180;

    // 0x141f3f158: cmp r10, rax
    *(bytes<0>*)<sym> = 0x80d20cfcefbf08fb;

    // 0x141f3f161: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v6221;

    // 0x141f3f1a3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x71b04c790e0ea094;

    // 0x141f3f1ac: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x141f3f1f9: cmp r10, rax
    *(bytes<0>*)<sym> = 0x57ef135b6454c4ba;

    // 0x141f3f201: mov dword ptr [rbp - 0xe4], ecx
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x141f3f2aa: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v6610;

    // 0x141f3f2c2: cmp r13, rax
    *(bytes<0>*)<sym> = t691;

    // 0x141f3f2dc: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t692;
    *(uint8_t*)0x7fff001fee2e = t692;

    // 0x141f3f31d: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fec67 = t693;
    *(uint8_t*)0x7fff001fec66 = t694;
    *(uint8_t*)0x7fff001fec65 = t695;
    *(uint8_t*)0x7fff001fec64 = t696;
    *(uint8_t*)0x7fff001fec63 = t697;
    *(uint8_t*)0x7fff001fec62 = t698;
    *(uint8_t*)0x7fff001fec61 = t699;
    *(uint64_t*)0x7fff001fec60 = v6709;

    // 0x141f3f335: cmp r10, rax
    *(bytes<0>*)<sym> = t700;

    // 0x141f3f36f: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fec67 = t701;
    *(uint8_t*)0x7fff001fec66 = t702;
    *(uint8_t*)0x7fff001fec65 = t703;
    *(uint8_t*)0x7fff001fec64 = t704;
    *(uint8_t*)0x7fff001fec63 = t705;
    *(uint8_t*)0x7fff001fec62 = t706;
    *(uint8_t*)0x7fff001fec61 = t707;
    *(uint64_t*)0x7fff001fec60 = v6800;

    // 0x141f3f38a: cmp r10, rax
    *(bytes<0>*)<sym> = t708;

    // 0x141f3f3c5: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6865;

    // 0x141f3f3cf: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3f3d7: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3f403: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3f41b: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3f429: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3f4b8: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3f500: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x7fff001fec67 = t709;
    *(uint8_t*)0x7fff001fec66 = t710;
    *(uint8_t*)0x7fff001fec65 = t711;
    *(uint8_t*)0x7fff001fec64 = t712;
    *(uint8_t*)0x7fff001fec63 = t713;
    *(uint8_t*)0x7fff001fec62 = t714;
    *(uint8_t*)0x7fff001fec61 = t715;
    *(uint64_t*)0x7fff001fec60 = v7357;

    // 0x141f3f518: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3f560: mov qword ptr [rcx + rdi], r10
    *(uint8_t*)0x7fff001fec67 = t716;
    *(uint8_t*)0x7fff001fec66 = t717;
    *(uint8_t*)0x7fff001fec65 = t718;
    *(uint8_t*)0x7fff001fec64 = t719;
    *(uint8_t*)0x7fff001fec63 = t720;
    *(uint8_t*)0x7fff001fec62 = t721;
    *(uint8_t*)0x7fff001fec61 = t722;
    *(uint64_t*)0x7fff001fec60 = v7446;

    // 0x141f3f56e: mov edi, r15d
    *(bytes<0>*)<sym> = t723;

    // 0x141f3f57e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3f5cb: movzx r10d, dil
    *(bytes<0>*)<sym> = t724;
    *(bytes<0>*)<sym> = t725;

    // 0x141f3f5dd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t726;
    *(uint8_t*)0x7fff001fee1e = t727;
    *(uint8_t*)0x7fff001fee1d = t728;
    *(uint8_t*)0x7fff001fee1c = t729;
    *(uint8_t*)0x7fff001fee1b = t730;
    *(uint8_t*)0x7fff001fee1a = t731;
    *(uint8_t*)0x7fff001fee19 = t732;
    *(uint64_t*)0x7fff001fee18 = v7596;

    // 0x141f3f5f6: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7631;

    // 0x141f3f627: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t733;
    *(uint8_t*)0x7fff001fedde = t734;
    *(uint8_t*)0x7fff001feddd = t735;
    *(uint8_t*)0x7fff001feddc = t736;
    *(uint8_t*)0x7fff001feddb = t737;
    *(uint8_t*)0x7fff001fedda = t738;
    *(uint8_t*)0x7fff001fedd9 = t739;
    *(uint64_t*)0x7fff001fedd8 = v7687;

    // 0x141f3f62f: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t740;
    *(uint8_t*)0x7fff001fedfe = t741;
    *(uint8_t*)0x7fff001fedfd = t742;
    *(uint8_t*)0x7fff001fedfc = t743;
    *(uint8_t*)0x7fff001fedfb = t744;
    *(uint8_t*)0x7fff001fedfa = t745;
    *(uint8_t*)0x7fff001fedf9 = t746;
    *(uint64_t*)0x7fff001fedf8 = v7711;

    // 0x141f3f64f: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v7753;

    // 0x141f3f657: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v7766;

    // 0x141f3f667: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v7793;

    // 0x141f3f682: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7835;

    // 0x141f3f6f6: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t747;
    *(uint8_t*)0x7fff001fee46 = t748;
    *(uint8_t*)0x7fff001fee45 = t749;
    *(uint8_t*)0x7fff001fee44 = t750;
    *(uint8_t*)0x7fff001fee43 = t751;
    *(uint8_t*)0x7fff001fee42 = t752;
    *(uint8_t*)0x7fff001fee41 = t753;
    *(uint64_t*)0x7fff001fee40 = v7604;

    // 0x141f3f6fd: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t754;
    *(uint8_t*)0x7fff001fee4e = t755;
    *(uint8_t*)0x7fff001fee4d = t756;
    *(uint8_t*)0x7fff001fee4c = t757;
    *(uint8_t*)0x7fff001fee4b = t758;
    *(uint8_t*)0x7fff001fee4a = t759;
    *(uint8_t*)0x7fff001fee49 = t760;
    *(uint64_t*)0x7fff001fee48 = v7961;

    // 0x141f3f701: mov qword ptr [r14 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t761;
    *(uint8_t*)0x7fff001fee76 = t762;
    *(uint8_t*)0x7fff001fee75 = t763;
    *(uint8_t*)0x7fff001fee74 = t764;
    *(uint8_t*)0x7fff001fee73 = t765;
    *(uint8_t*)0x7fff001fee72 = t766;
    *(uint8_t*)0x7fff001fee71 = t767;
    *(uint64_t*)0x7fff001fee70 = v7931;

    // 0x141f3f705: mov qword ptr [r14 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7874;

    // 0x141f3f71f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8020;

    // 0x141f3f729: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v7585;

    // 0x141f3f733: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v8058;

    // 0x141f3f741: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t768;
    *(uint8_t*)0x7fff001fee96 = t769;
    *(uint8_t*)0x7fff001fee95 = t770;
    *(uint8_t*)0x7fff001fee94 = t771;
    *(uint8_t*)0x7fff001fee93 = t772;
    *(uint8_t*)0x7fff001fee92 = t773;
    *(uint8_t*)0x7fff001fee91 = t774;
    *(uint64_t*)0x7fff001fee90 = v8080;

    // 0x141f3f792: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v8122;

    // 0x141f3f7c3: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v8207;

    // 0x141f3f8a1: movzx ecx, cl
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x141f3f8d7: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t777;
    *(uint8_t*)0x7fff001feece = t778;
    *(uint8_t*)0x7fff001feecd = t779;
    *(uint8_t*)0x7fff001feecc = t780;
    *(uint8_t*)0x7fff001feecb = t781;
    *(uint8_t*)0x7fff001feeca = t782;
    *(uint8_t*)0x7fff001feec9 = t783;
    *(uint64_t*)0x7fff001feec8 = v8253;

    // 0x141f3f8de: mov qword ptr [r14 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8526;

    // 0x141f3f8e5: mov qword ptr [r14 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8536;

    // 0x141f3f9d0: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t784;
    *(uint8_t*)0x7fff001fef36 = t785;
    *(uint8_t*)0x7fff001fef35 = t786;
    *(uint8_t*)0x7fff001fef34 = t787;
    *(uint8_t*)0x7fff001fef33 = t788;
    *(uint8_t*)0x7fff001fef32 = t789;
    *(uint8_t*)0x7fff001fef31 = t790;
    *(uint64_t*)0x7fff001fef30 = v8855;

    // 0x141f3fa54: mov qword ptr [r14 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t791;
    *(uint8_t*)0x7fff001fef66 = t792;
    *(uint8_t*)0x7fff001fef65 = t793;
    *(uint8_t*)0x7fff001fef64 = t794;
    *(uint8_t*)0x7fff001fef63 = t795;
    *(uint8_t*)0x7fff001fef62 = t796;
    *(uint8_t*)0x7fff001fef61 = t797;
    *(uint64_t*)0x7fff001fef60 = v8988;

    // 0x141f3fa70: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9023;

    // 0x141f3fab2: mov qword ptr [r14 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v9093;

    // 0x141f3fad2: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t798;
    *(uint8_t*)0x7fff001fefb6 = t799;
    *(uint8_t*)0x7fff001fefb5 = t800;
    *(uint8_t*)0x7fff001fefb4 = t801;
    *(uint8_t*)0x7fff001fefb3 = t802;
    *(uint8_t*)0x7fff001fefb2 = t803;
    *(uint8_t*)0x7fff001fefb1 = t804;
    *(uint64_t*)0x7fff001fefb0 = v9128;

    // 0x141f3fb2a: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9207;

    // 0x141f3fb38: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9226;

    // 0x1422843ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t805;
    *(uint8_t*)0x7fff001fee36 = t806;
    *(uint8_t*)0x7fff001fee35 = t807;
    *(uint8_t*)0x7fff001fee34 = t808;
    *(uint8_t*)0x7fff001fee33 = t809;
    *(uint8_t*)0x7fff001fee32 = t810;
    *(uint8_t*)0x7fff001fee31 = t811;
    *(uint64_t*)0x7fff001fee30 = v9457;

    // 0x142284491: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x25;
    *(uint8_t*)0x7fff001fece6 = 0x81;
    *(uint8_t*)0x7fff001fece5 = 0x63;
    *(uint8_t*)0x7fff001fece4 = 0xa;
    *(uint8_t*)0x7fff001fece3 = 0x78;
    *(uint8_t*)0x7fff001fece2 = 0x1;
    *(uint8_t*)0x7fff001fece1 = 0x30;
    *(uint64_t*)0x7fff001fece0 = v9614;

    // 0x1422844b6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t812;
    *(uint8_t*)0x7fff001fecee = t813;
    *(uint8_t*)0x7fff001feced = t814;
    *(uint8_t*)0x7fff001fecec = t815;
    *(uint8_t*)0x7fff001feceb = t816;
    *(uint8_t*)0x7fff001fecea = t817;
    *(uint8_t*)0x7fff001fece9 = t818;
    *(uint64_t*)0x7fff001fece8 = v9657;

    // 0x1422844c7: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t819;
    *(uint8_t*)0x7fff001feda6 = t820;
    *(uint8_t*)0x7fff001feda5 = t821;
    *(uint8_t*)0x7fff001feda4 = t822;
    *(uint8_t*)0x7fff001feda3 = t823;
    *(uint8_t*)0x7fff001feda2 = t824;
    *(uint8_t*)0x7fff001feda1 = t825;
    *(uint64_t*)0x7fff001feda0 = v9488;

    // 0x1422844f3: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t826;
    *(uint8_t*)0x7fff001fee2e = t827;
    *(uint8_t*)0x7fff001fee2d = t828;
    *(uint8_t*)0x7fff001fee2c = t829;
    *(uint8_t*)0x7fff001fee2b = t830;
    *(uint8_t*)0x7fff001fee2a = t831;
    *(uint8_t*)0x7fff001fee29 = t832;
    *(uint64_t*)0x7fff001fee28 = v9633;

    // 0x142284504: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t833;
    *(uint8_t*)0x7fff001fecf6 = t834;
    *(uint8_t*)0x7fff001fecf5 = t835;
    *(uint8_t*)0x7fff001fecf4 = t836;
    *(uint8_t*)0x7fff001fecf3 = t837;
    *(uint8_t*)0x7fff001fecf2 = t838;
    *(uint8_t*)0x7fff001fecf1 = t839;
    *(uint64_t*)0x7fff001fecf0 = v9759;

    // 0x14228454f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t840;
    *(uint8_t*)0x7fff001fecfe = t841;
    *(uint8_t*)0x7fff001fecfd = t842;
    *(uint8_t*)0x7fff001fecfc = t843;
    *(uint8_t*)0x7fff001fecfb = t844;
    *(uint8_t*)0x7fff001fecfa = t845;
    *(uint8_t*)0x7fff001fecf9 = t846;
    *(uint64_t*)0x7fff001fecf8 = v9853;

    // 0x14228455e: and ecx, edx
    *(bytes<0>*)<sym> = t847;

    // 0x142284560: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v9511;

    // 0x14228456f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t848;
    *(uint8_t*)0x7fff001fee26 = t849;
    *(uint8_t*)0x7fff001fee25 = t850;
    *(uint8_t*)0x7fff001fee24 = t851;
    *(uint8_t*)0x7fff001fee23 = t852;
    *(uint8_t*)0x7fff001fee22 = t853;
    *(uint8_t*)0x7fff001fee21 = t854;
    *(uint64_t*)0x7fff001fee20 = v9876;

    // 0x14228457f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6f737ae01af26f3;

    // 0x142284586: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9930;

    // 0x142284599: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6f737ae01af26f4;

    // 0x1422845ac: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x18ae73e78ec978f4;

    // 0x1422845b3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9979;

    // 0x1422845c1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x18ae73e78ec978f3;

    // 0x1422845cc: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10004;

    // 0x14228462b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t855;
    *(uint8_t*)0x7fff001fee0e = t856;
    *(uint8_t*)0x7fff001fee0d = t857;
    *(uint8_t*)0x7fff001fee0c = t858;
    *(uint8_t*)0x7fff001fee0b = t859;
    *(uint8_t*)0x7fff001fee0a = t860;
    *(uint8_t*)0x7fff001fee09 = t861;
    *(uint64_t*)0x7fff001fee08 = v10135;

    // 0x142284637: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v10154;

    // 0x14228466b: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xf4;
    *(uint8_t*)0x7fff001fedb6 = 0x3c;
    *(uint8_t*)0x7fff001fedb5 = 0xd1;
    *(uint8_t*)0x7fff001fedb4 = 0x5b;
    *(uint8_t*)0x7fff001fedb3 = 0xba;
    *(uint8_t*)0x7fff001fedb2 = 0x31;
    *(uint8_t*)0x7fff001fedb1 = 0x1c;
    *(uint64_t*)0x7fff001fedb0 = v9490;

    // 0x142284689: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v10242;

    // 0x1422846b1: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x92;
    *(uint8_t*)0x7fff001fed7e = 0x72;
    *(uint8_t*)0x7fff001fed7d = 0x68;
    *(uint8_t*)0x7fff001fed7c = 0x98;
    *(uint8_t*)0x7fff001fed7b = 0xfb;
    *(uint8_t*)0x7fff001fed7a = 0xb;
    *(uint8_t*)0x7fff001fed79 = 0xd2;
    *(uint64_t*)0x7fff001fed78 = v10288;

    // 0x142284775: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0xa6516f8d;

    // 0x14228477c: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v10526;

    // 0x142284784: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v10541;

    // 0x142284791: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xbd;
    *(uint8_t*)0x7fff001fed1d = 0xef;
    *(uint8_t*)0x7fff001fed1c = 0xf3;
    *(uint8_t*)0x7fff001fed1b = 0xb6;
    *(uint8_t*)0x7fff001fed1a = 0xdb;
    *(uint8_t*)0x7fff001fed19 = 0xe9;
    *(uint64_t*)0x7fff001fed18 = v10565;

    // 0x1422847c9: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v9484;

    // 0x1422847d4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t862;
    *(uint8_t*)0x7fff001fed76 = t863;
    *(uint8_t*)0x7fff001fed75 = t864;
    *(uint8_t*)0x7fff001fed74 = t865;
    *(uint8_t*)0x7fff001fed73 = t866;
    *(uint8_t*)0x7fff001fed72 = t867;
    *(uint8_t*)0x7fff001fed71 = t868;
    *(uint64_t*)0x7fff001fed70 = v10638;

    // 0x1422847df: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t869;
    *(uint8_t*)0x7fff001fedfe = t870;
    *(uint8_t*)0x7fff001fedfd = t871;
    *(uint8_t*)0x7fff001fedfc = t872;
    *(uint8_t*)0x7fff001fedfb = t873;
    *(uint8_t*)0x7fff001fedfa = t874;
    *(uint8_t*)0x7fff001fedf9 = t875;
    *(uint64_t*)0x7fff001fedf8 = v10651;

    // 0x1422847e7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t876;
    *(uint8_t*)0x7fff001fedce = t877;
    *(uint8_t*)0x7fff001fedcd = t878;
    *(uint8_t*)0x7fff001fedcc = t879;
    *(uint8_t*)0x7fff001fedcb = t880;
    *(uint8_t*)0x7fff001fedca = t881;
    *(uint8_t*)0x7fff001fedc9 = t882;
    *(uint64_t*)0x7fff001fedc8 = v10664;

    // 0x1422847ef: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10677;

    // 0x1422847f7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t883;
    *(uint8_t*)0x7fff001fedf6 = t884;
    *(uint8_t*)0x7fff001fedf5 = t885;
    *(uint8_t*)0x7fff001fedf4 = t886;
    *(uint8_t*)0x7fff001fedf3 = t887;
    *(uint8_t*)0x7fff001fedf2 = t888;
    *(uint8_t*)0x7fff001fedf1 = t889;
    *(uint64_t*)0x7fff001fedf0 = v10690;

    // 0x142284802: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t890;
    *(uint8_t*)0x7fff001fed96 = t891;
    *(uint8_t*)0x7fff001fed95 = t892;
    *(uint8_t*)0x7fff001fed94 = t893;
    *(uint8_t*)0x7fff001fed93 = t894;
    *(uint8_t*)0x7fff001fed92 = t895;
    *(uint8_t*)0x7fff001fed91 = t896;
    *(uint64_t*)0x7fff001fed90 = v10703;

    // 0x142284810: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t897;
    *(uint8_t*)0x7fff001fed2e = t898;
    *(uint8_t*)0x7fff001fed2d = t899;
    *(uint8_t*)0x7fff001fed2c = t900;
    *(uint8_t*)0x7fff001fed2b = t901;
    *(uint8_t*)0x7fff001fed2a = t902;
    *(uint8_t*)0x7fff001fed29 = t903;
    *(uint64_t*)0x7fff001fed28 = v10716;

    // 0x14228481e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t904;
    *(uint8_t*)0x7fff001fecde = t905;
    *(uint8_t*)0x7fff001fecdd = t906;
    *(uint8_t*)0x7fff001fecdc = t907;
    *(uint8_t*)0x7fff001fecdb = t908;
    *(uint8_t*)0x7fff001fecda = t909;
    *(uint8_t*)0x7fff001fecd9 = t910;
    *(uint64_t*)0x7fff001fecd8 = v10729;

    // 0x14228482c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10742;

    // 0x142284841: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t911;
    *(uint8_t*)0x7fff001fed9e = t912;
    *(uint8_t*)0x7fff001fed9d = t913;
    *(uint8_t*)0x7fff001fed9c = t914;
    *(uint8_t*)0x7fff001fed9b = t915;
    *(uint8_t*)0x7fff001fed9a = t916;
    *(uint8_t*)0x7fff001fed99 = t917;
    *(uint64_t*)0x7fff001fed98 = v10757;

    // 0x142284852: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14228486d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xfd;
    *(uint8_t*)0x7fff001fed26 = 0xbb;
    *(uint8_t*)0x7fff001fed25 = 0xf9;
    *(uint8_t*)0x7fff001fed24 = 0xfc;
    *(uint8_t*)0x7fff001fed23 = 0xa3;
    *(uint8_t*)0x7fff001fed22 = 0xa2;
    *(uint8_t*)0x7fff001fed21 = 0x4f;
    *(uint64_t*)0x7fff001fed20 = v10811;

    // 0x142284882: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10833;

    // 0x1422848f8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t918;
    *(uint8_t*)0x7fff001fedd6 = t919;
    *(uint8_t*)0x7fff001fedd5 = t920;
    *(uint8_t*)0x7fff001fedd4 = t921;
    *(uint8_t*)0x7fff001fedd3 = t922;
    *(uint8_t*)0x7fff001fedd2 = t923;
    *(uint8_t*)0x7fff001fedd1 = t924;
    *(uint64_t*)0x7fff001fedd0 = v10969;

    // 0x14228497a: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10556;

    // 0x142284988: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11128;

    // 0x142284a30: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10755;

    // 0x142284a6a: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t925;
    *(uint8_t*)0x7fff001fed4e = t926;
    *(uint8_t*)0x7fff001fed4d = t927;
    *(uint8_t*)0x7fff001fed4c = t928;
    *(uint8_t*)0x7fff001fed4b = t929;
    *(uint8_t*)0x7fff001fed4a = t930;
    *(uint8_t*)0x7fff001fed49 = t931;
    *(uint64_t*)0x7fff001fed48 = v11396;

    // 0x142284a74: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x9;
    *(uint8_t*)0x7fff001fedbe = 0xe;
    *(uint8_t*)0x7fff001fedbd = 0x37;
    *(uint8_t*)0x7fff001fedbc = 0x7c;
    *(uint8_t*)0x7fff001fedbb = 0xdd;
    *(uint8_t*)0x7fff001fedba = 0xa;
    *(uint8_t*)0x7fff001fedb9 = 0xe3;
    *(uint64_t*)0x7fff001fedb8 = v11411;

    // 0x142284a8b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x3e;
    *(uint8_t*)0x7fff001fed36 = 0x4e;
    *(uint8_t*)0x7fff001fed35 = 0xbf;
    *(uint8_t*)0x7fff001fed34 = 0x3;
    *(uint8_t*)0x7fff001fed33 = 0xf7;
    *(uint8_t*)0x7fff001fed32 = 0x4f;
    *(uint8_t*)0x7fff001fed31 = 0xf3;
    *(uint64_t*)0x7fff001fed30 = v11446;

    // 0x142284acc: mov dword ptr [rcx + r10], ebx
    *(uint8_t*)0x7fff001fecb3 = 0xa6;
    *(uint8_t*)0x7fff001fecb2 = 0x51;
    *(uint8_t*)0x7fff001fecb1 = 0x6f;
    *(uint32_t*)0x7fff001fecb0 = 0xa6516f8d;

    // 0x142284ae9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x26;
    *(uint8_t*)0x7fff001fed3e = 0x14;
    *(uint8_t*)0x7fff001fed3d = 0x62;
    *(uint8_t*)0x7fff001fed3c = 0x9;
    *(uint8_t*)0x7fff001fed3b = 0x82;
    *(uint8_t*)0x7fff001fed3a = 0x83;
    *(uint8_t*)0x7fff001fed39 = 0x86;
    *(uint64_t*)0x7fff001fed38 = v11546;

    // 0x142284b19: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11604;

    // 0x142284ba9: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t932;
    *(uint8_t*)0x7fff001fedc6 = t933;
    *(uint8_t*)0x7fff001fedc5 = t934;
    *(uint8_t*)0x7fff001fedc4 = t935;
    *(uint8_t*)0x7fff001fedc3 = t936;
    *(uint8_t*)0x7fff001fedc2 = t937;
    *(uint8_t*)0x7fff001fedc1 = t938;
    *(uint64_t*)0x7fff001fedc0 = v11767;

    // 0x142284c87: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12029;

    // 0x142284c93: and edi, r8d
    *(bytes<0>*)<sym> = t939;

    // 0x142284c96: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t940;
    *(uint8_t*)0x7fff001fee26 = t941;
    *(uint8_t*)0x7fff001fee25 = t942;
    *(uint8_t*)0x7fff001fee24 = t943;
    *(uint8_t*)0x7fff001fee23 = t944;
    *(uint8_t*)0x7fff001fee22 = t945;
    *(uint8_t*)0x7fff001fee21 = t946;
    *(uint64_t*)0x7fff001fee20 = v12049;

    // 0x142284cc2: and eax, r11d
    *(bytes<0>*)<sym> = t947;

    // 0x142284cc8: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t948;
    *(uint8_t*)0x7fff001fee2e = t949;
    *(uint8_t*)0x7fff001fee2d = t950;
    *(uint8_t*)0x7fff001fee2c = t951;
    *(uint8_t*)0x7fff001fee2b = t952;
    *(uint8_t*)0x7fff001fee2a = t953;
    *(uint8_t*)0x7fff001fee29 = t954;
    *(uint64_t*)0x7fff001fee28 = v12113;

    // 0x142284d01: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x5b;
    *(uint8_t*)0x7fff001fed66 = 0x90;
    *(uint8_t*)0x7fff001fed65 = 0xcb;
    *(uint8_t*)0x7fff001fed64 = 0x98;
    *(uint8_t*)0x7fff001fed63 = 0xd3;
    *(uint8_t*)0x7fff001fed62 = 0xac;
    *(uint8_t*)0x7fff001fed61 = 0x3f;
    *(uint64_t*)0x7fff001fed60 = v12042;

    // 0x142284d23: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t955;
    *(uint8_t*)0x7fff001fed5e = t956;
    *(uint8_t*)0x7fff001fed5d = t957;
    *(uint8_t*)0x7fff001fed5c = t958;
    *(uint8_t*)0x7fff001fed5b = t959;
    *(uint8_t*)0x7fff001fed5a = t960;
    *(uint8_t*)0x7fff001fed59 = t961;
    *(uint64_t*)0x7fff001fed58 = v12242;

    // 0x142284e36: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12547;

    // 0x142284e5b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12586;

    // 0x142284e9a: mov qword ptr [r15 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12643;

    // 0x142284ef3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t962;
    *(uint8_t*)0x7fff001fedee = t963;
    *(uint8_t*)0x7fff001feded = t964;
    *(uint8_t*)0x7fff001fedec = t965;
    *(uint8_t*)0x7fff001fedeb = t966;
    *(uint8_t*)0x7fff001fedea = t967;
    *(uint8_t*)0x7fff001fede9 = t968;
    *(uint64_t*)0x7fff001fede8 = v12779;

    // 0x142284f32: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x93;
    *(uint8_t*)0x7fff001fedfe = 0x50;
    *(uint8_t*)0x7fff001fedfd = 0xea;
    *(uint8_t*)0x7fff001fedfc = 0x3e;
    *(uint8_t*)0x7fff001fedfb = 0xfb;
    *(uint8_t*)0x7fff001fedfa = 0xdf;
    *(uint8_t*)0x7fff001fedf9 = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v12829;

    // 0x142284f43: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x8f;
    *(uint8_t*)0x7fff001fedd6 = 0x9f;
    *(uint8_t*)0x7fff001fedd5 = 0xd0;
    *(uint8_t*)0x7fff001fedd4 = 0xe2;
    *(uint8_t*)0x7fff001fedd3 = 0x91;
    *(uint8_t*)0x7fff001fedd2 = 0x69;
    *(uint8_t*)0x7fff001fedd1 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v12849;

    // 0x142284f5d: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12870;

    // 0x14228503d: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t969;
    *(uint8_t*)0x7fff001fedce = t970;
    *(uint8_t*)0x7fff001fedcd = t971;
    *(uint8_t*)0x7fff001fedcc = t972;
    *(uint8_t*)0x7fff001fedcb = t973;
    *(uint8_t*)0x7fff001fedca = t974;
    *(uint8_t*)0x7fff001fedc9 = t975;
    *(uint64_t*)0x7fff001fedc8 = v13206;

    // 0x14228506e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13298;

    // 0x1422850c6: or r12d, ebx
    *(bytes<0>*)<sym> = t976;

    // 0x1422850c9: cmp r10, r11
    *(bytes<0>*)<sym> = t977;

    // 0x1422850cc: adc edi, ebx
    *(bytes<0>*)<sym> = t978;

    // 0x1422850d1: cmp r10, r9
    *(bytes<0>*)<sym> = v13370;

    // 0x1422850d4: sbb edi, r12d
    *(bytes<0>*)<sym> = t979;

    // 0x1422850fb: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13282;

    // 0x14228514e: movzx esi, sil
    *(bytes<0>*)<sym> = t980;
    *(bytes<0>*)<sym> = t981;

    // 0x142285152: and esi, ebx
    *(bytes<0>*)<sym> = t982;

    // 0x142285154: or esi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t983;

    // 0x1422851ae: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t984;
    *(uint8_t*)0x7fff001fedf6 = t985;
    *(uint8_t*)0x7fff001fedf5 = t986;
    *(uint8_t*)0x7fff001fedf4 = t987;
    *(uint8_t*)0x7fff001fedf3 = t988;
    *(uint8_t*)0x7fff001fedf2 = t989;
    *(uint8_t*)0x7fff001fedf1 = t990;
    *(uint64_t*)0x7fff001fedf0 = v13686;

    // 0x1422851e2: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = t991;
    *(uint8_t*)0x7fff001fee46 = t992;
    *(uint8_t*)0x7fff001fee45 = t993;
    *(uint8_t*)0x7fff001fee44 = t994;
    *(uint8_t*)0x7fff001fee43 = t995;
    *(uint8_t*)0x7fff001fee42 = t996;
    *(uint8_t*)0x7fff001fee41 = t997;
    *(uint64_t*)0x7fff001fee40 = v13741;

    // 0x1422851e5: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t998;
    *(uint8_t*)0x7fff001fee4e = t999;
    *(uint8_t*)0x7fff001fee4d = t1000;
    *(uint8_t*)0x7fff001fee4c = t1001;
    *(uint8_t*)0x7fff001fee4b = t1002;
    *(uint8_t*)0x7fff001fee4a = t1003;
    *(uint8_t*)0x7fff001fee49 = t1004;
    *(uint64_t*)0x7fff001fee48 = v13084;

    // 0x1422851e9: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1005;
    *(uint8_t*)0x7fff001fee76 = t1006;
    *(uint8_t*)0x7fff001fee75 = t1007;
    *(uint8_t*)0x7fff001fee74 = t1008;
    *(uint8_t*)0x7fff001fee73 = t1009;
    *(uint8_t*)0x7fff001fee72 = t1010;
    *(uint8_t*)0x7fff001fee71 = t1011;
    *(uint64_t*)0x7fff001fee70 = v13288;

    // 0x1422851ed: mov qword ptr [r15 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t1012;
    *(uint8_t*)0x7fff001fee96 = t1013;
    *(uint8_t*)0x7fff001fee95 = t1014;
    *(uint8_t*)0x7fff001fee94 = t1015;
    *(uint8_t*)0x7fff001fee93 = t1016;
    *(uint8_t*)0x7fff001fee92 = t1017;
    *(uint8_t*)0x7fff001fee91 = t1018;
    *(uint64_t*)0x7fff001fee90 = v13328;

    // 0x1422851f1: mov qword ptr [r15 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t1019;
    *(uint8_t*)0x7fff001feece = t1020;
    *(uint8_t*)0x7fff001feecd = t1021;
    *(uint8_t*)0x7fff001feecc = t1022;
    *(uint8_t*)0x7fff001feecb = t1023;
    *(uint8_t*)0x7fff001feeca = t1024;
    *(uint8_t*)0x7fff001feec9 = t1025;
    *(uint64_t*)0x7fff001feec8 = v13521;

    // 0x1422851f8: mov qword ptr [r15 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t1026;
    *(uint8_t*)0x7fff001fef2e = t1027;
    *(uint8_t*)0x7fff001fef2d = t1028;
    *(uint8_t*)0x7fff001fef2c = t1029;
    *(uint8_t*)0x7fff001fef2b = t1030;
    *(uint8_t*)0x7fff001fef2a = t1031;
    *(uint8_t*)0x7fff001fef29 = t1032;
    *(uint64_t*)0x7fff001fef28 = v13682;

    // 0x142285275: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t1033;
    *(uint8_t*)0x7fff001fed9e = t1034;
    *(uint8_t*)0x7fff001fed9d = t1035;
    *(uint8_t*)0x7fff001fed9c = t1036;
    *(uint8_t*)0x7fff001fed9b = t1037;
    *(uint8_t*)0x7fff001fed9a = t1038;
    *(uint8_t*)0x7fff001fed99 = t1039;
    *(uint64_t*)0x7fff001fed98 = v13906;

    // 0x14228530b: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1040;
    *(uint8_t*)0x7fff001fef36 = t1041;
    *(uint8_t*)0x7fff001fef35 = t1042;
    *(uint8_t*)0x7fff001fef34 = t1043;
    *(uint8_t*)0x7fff001fef33 = t1044;
    *(uint8_t*)0x7fff001fef32 = t1045;
    *(uint8_t*)0x7fff001fef31 = t1046;
    *(uint64_t*)0x7fff001fef30 = v14065;

    // 0x14228532d: mov qword ptr [r15 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = t1047;
    *(uint8_t*)0x7fff001fef3e = t1048;
    *(uint8_t*)0x7fff001fef3d = t1049;
    *(uint8_t*)0x7fff001fef3c = t1050;
    *(uint8_t*)0x7fff001fef3b = t1051;
    *(uint8_t*)0x7fff001fef3a = t1052;
    *(uint8_t*)0x7fff001fef39 = t1053;
    *(uint64_t*)0x7fff001fef38 = v14107;

    // 0x1422853fb: mov qword ptr [r12 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t1054;
    *(uint8_t*)0x7fff001fef9e = t1055;
    *(uint8_t*)0x7fff001fef9d = t1056;
    *(uint8_t*)0x7fff001fef9c = t1057;
    *(uint8_t*)0x7fff001fef9b = t1058;
    *(uint8_t*)0x7fff001fef9a = t1059;
    *(uint8_t*)0x7fff001fef99 = t1060;
    *(uint64_t*)0x7fff001fef98 = v14334;

    // 0x14228544a: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1061;
    *(uint8_t*)0x7fff001fefb6 = t1062;
    *(uint8_t*)0x7fff001fefb5 = t1063;
    *(uint8_t*)0x7fff001fefb4 = t1064;
    *(uint8_t*)0x7fff001fefb3 = t1065;
    *(uint8_t*)0x7fff001fefb2 = t1066;
    *(uint8_t*)0x7fff001fefb1 = t1067;
    *(uint64_t*)0x7fff001fefb0 = v14457;

    // 0x142285497: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1068;
    *(uint8_t*)0x7fff001fefde = t1069;
    *(uint8_t*)0x7fff001fefdd = t1070;
    *(uint8_t*)0x7fff001fefdc = t1071;
    *(uint8_t*)0x7fff001fefdb = t1072;
    *(uint8_t*)0x7fff001fefda = t1073;
    *(uint8_t*)0x7fff001fefd9 = t1074;
    *(uint64_t*)0x7fff001fefd8 = v14534;

    // 0x1403a420b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1403a4210;

    // 0x1403a4218: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1403a421c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1075;
    *(uint8_t*)0x7fff001feff6 = t1076;
    *(uint8_t*)0x7fff001feff5 = t1077;
    *(uint8_t*)0x7fff001feff4 = t1078;
    *(uint8_t*)0x7fff001feff3 = t1079;
    *(uint8_t*)0x7fff001feff2 = t1080;
    *(uint8_t*)0x7fff001feff1 = t1081;
    *(uint64_t*)0x7fff001feff0 = v14737;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1082;
    *(uint8_t*)0x7fff001fefee = t1083;
    *(uint8_t*)0x7fff001fefed = t1084;
    *(uint8_t*)0x7fff001fefec = t1085;
    *(uint8_t*)0x7fff001fefeb = t1086;
    *(uint8_t*)0x7fff001fefea = t1087;
    *(uint8_t*)0x7fff001fefe9 = t1088;
    *(uint64_t*)0x7fff001fefe8 = v14745;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1089;
    *(uint8_t*)0x7fff001fefe6 = t1090;
    *(uint8_t*)0x7fff001fefe5 = t1091;
    *(uint8_t*)0x7fff001fefe4 = t1092;
    *(uint8_t*)0x7fff001fefe3 = t1093;
    *(uint8_t*)0x7fff001fefe2 = t1094;
    *(uint8_t*)0x7fff001fefe1 = t1095;
    *(uint64_t*)0x7fff001fefe0 = v14777;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v14775;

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
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;
```
