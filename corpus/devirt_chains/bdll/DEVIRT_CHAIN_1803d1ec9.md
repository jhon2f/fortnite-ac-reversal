# Devirtualized pseudocode — chain bdll_1803d1ec9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1ec9` |
| seed | `0xf5871a659e495cc5` |
| insns_emulated | `4000` |
| expected_insns | `970` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a749c4e30461b15` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1935 |
| raw mem_writes | 5995 |
| stmts after lifting | 4333 |
| constant-only writes before fold | 2163 |
| constant-only writes after fold  | 2163 |
| byte-stores coalesced | 215 |
| stmts killed by DCE | 1631 |
| CSE duplicate RHS avoided | 156 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.57 |

## Final register state (meta.final_regs)

```
   rax = 0x1a749c4e30460cb9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1a749c4e30461b17
```

## CSE common sub-expressions

```
    t1 = (v2946 * v2805)
    t2 = (v2967 ^ v2965)
    t3 = (v2969 * v2965)
    t4 = (v2980 >> 0x3c)
    t5 = (v2989 >> 0x20)
    t6 = (v2991 >> (zext<64>(extract<7:0>(v2982)) & 0x3f))
    t7 = (v2998 ^ v2976)
    t8 = (v3013 * v2965)
    t9 = (v3026 ^ v3024)
   t10 = (v3028 * v3024)
   t11 = (v3039 >> 0x3c)
   t12 = (v3048 >> 0x20)
   t13 = (v3050 >> (zext<64>(extract<7:0>(v3041)) & 0x3f))
   t14 = (v3057 ^ v3035)
   t15 = (v3064 * v3024)
   t16 = (v3071 ^ v3020)
   t17 = (v3084 ^ v3075)
   t18 = (v3095 ^ v3093)
   t19 = (v3097 * v3093)
   t20 = (v3108 >> 0x3c)
   t21 = (v3117 >> 0x20)
   t22 = (v3119 >> (zext<64>(extract<7:0>(v3110)) & 0x3f))
   t23 = (v3126 ^ v3104)
   t24 = (v3133 * v3093)
   t25 = (v3140 ^ v3082)
   t26 = (v3162 ^ v3144)
   t27 = (v3164 | v3086)
   t28 = concat(0x0, ((v3183 == 1) ? 0x1 : 0x0))
   t29 = (v3189 ^ v3187)
   t30 = (v3191 * v3187)
   t31 = (v3202 >> 0x3c)
   t32 = (v3211 >> 0x20)
   t33 = (v3213 >> (zext<64>(extract<7:0>(v3204)) & 0x3f))
   t34 = (v3220 ^ v3198)
   t35 = (v3227 * v3187)
   t36 = (v3234 ^ v3082)
   t37 = concat(0x0, ((v3253 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3259)
   t39 = (v3278 * v3260)
   t40 = (v3280 + v2234)
   t41 = (v3398 * v2952)
   t42 = zext<?>(v3404)
   t43 = zext<?>(v3407)
   t44 = zext<?>(v3415)
   t45 = zext<?>(v3420)
   t46 = (v3437 >> 0x1e)
   t47 = zext<?>(v3446)
   t48 = zext<?>(v3449)
   t49 = concat(0x0, (((~(v3466) & ~(v3470)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3474)
   t51 = zext<?>(v3483)
   t52 = (v3484 << 0x1e)
   t53 = (v3421 | v3488)
   t54 = zext<?>(v3502)
   t55 = (v3530 >> 0x3c)
   t56 = concat(0x0, extract<7:0>(v3532))
   t57 = concat(extract<63:8>(v3503), (((~(v3549) & ~(v3553)) == 1) ? 0x1 : 0x0))
   t58 = concat(extract<63:8>(v3475), ((v3562 == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, ((((~(v3466) & ~(v3470)) == 1) ? 0x1 : 0x0) & ((v3562 == 1) ? 0x1 : 0x0)))
   t60 = concat(0x0, (((((~(v3466) & ~(v3470)) == 1) ? 0x1 : 0x0) & ((v3562 == 1) ? 0x1 : 0x0)) | (((~(v3549) & ~(v3553)) == 1) ? 0x1 : 0x0)))
   t61 = concat(0x0, ((((((~(v3466) & ~(v3470)) == 1) ? 0x1 : 0x0) & ((v3562 == 1) ? 0x1 : 0x0)) | (((~(v3549) & ~(v3553)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3532)))
   t62 = zext<?>(v3589)
   t63 = (v3590 << 0x3c)
   t64 = (v3495 & v3599)
   t65 = (v3601 | v3592)
   t66 = (v3617 - v3608)
   t67 = zext<?>(v3699)
   t68 = zext<?>(v3708)
   t69 = concat(0x0, (((~(v3734) & ~(v3738)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v3742)
   t71 = zext<?>(v3751)
   t72 = zext<?>(v3760)
   t73 = (v3752 << 0x1e)
   t74 = (v3709 | v3768)
   t75 = concat(extract<63:8>(v3761), (((~(v3799) & ~(v3803)) == 1) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v3743), ((v3812 == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, ((((~(v3734) & ~(v3738)) == 1) ? 0x1 : 0x0) & ((v3812 == 1) ? 0x1 : 0x0)))
   t78 = concat(0x0, (((((~(v3734) & ~(v3738)) == 1) ? 0x1 : 0x0) & ((v3812 == 1) ? 0x1 : 0x0)) | (((~(v3799) & ~(v3803)) == 1) ? 0x1 : 0x0)))
   t79 = concat(0x0, ((((((~(v3734) & ~(v3738)) == 1) ? 0x1 : 0x0) & ((v3812 == 1) ? 0x1 : 0x0)) | (((~(v3799) & ~(v3803)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3532)))
   t80 = (v3775 & v3838)
   t81 = zext<?>(v3848)
   t82 = (v3849 << 0x3c)
   t83 = (v3840 | v3851)
   t84 = (v3865 - v3858)
   t85 = zext<?>(v4361)
   t86 = zext<?>(v4414)
   t87 = zext<?>(v4422)
   t88 = zext<?>(v4430)
   t89 = (v4353 - v3858)
   t90 = (v4438 - v3875)
   t91 = zext<?>(v4478)
   t92 = concat(extract<63:16>(v4479), extract<15:0>(v4478))
   t93 = (v3875 + v3858)
   t94 = zext<?>(v4527)
   t95 = zext<?>(v4536)
   t96 = zext<?>(v4544)
   t97 = zext<?>(v4554)
   t98 = (v4625 * v4688)
   t99 = (v4704 - v4690)
  t100 = (v4690 + v4337)
  t101 = (v4680 * v4688)
  t102 = (v4337 + v4722)
  t103 = (v2948 ^ v4745)
  t104 = (v4747 * v4745)
  t105 = (v4758 >> 0x3c)
  t106 = (v4767 >> 0x20)
  t107 = (v4769 >> (zext<64>(extract<7:0>(v4760)) & 0x3f))
  t108 = (v4696 - v4722)
  t109 = (v4776 ^ v4754)
  t110 = (v4791 * v4745)
  t111 = (v4798 ^ v3082)
  t112 = (v5026 + v4802)
  t113 = (v5028 * v4688)
  t114 = (v5228 - v5036)
  t115 = (v5238 + v5230)
  t116 = (v5471 - v5294)
  t117 = (v5663 - v5294)
  t118 = (v5670 - v5485)
  t119 = (v5697 + v5689)
  t120 = (v5711 + v5294)
  t121 = (v5713 + v5721)
  t122 = (v5721 + v5294)
  t123 = (v5758 ^ v5754)
  t124 = (v5760 * v5754)
  t125 = (v5771 >> 0x3c)
  t126 = (v5780 >> 0x20)
  t127 = (v5782 >> (zext<64>(extract<7:0>(v5773)) & 0x3f))
  t128 = (v5796 - v5746)
  t129 = (v5789 ^ v5767)
  t130 = (v5806 * v5754)
  t131 = (v5819 ^ v5817)
  t132 = (v5821 * v5817)
  t133 = (v5832 >> 0x3c)
  t134 = (v5841 >> 0x20)
  t135 = (v5843 >> (zext<64>(extract<7:0>(v5834)) & 0x3f))
  t136 = (v5850 ^ v5828)
  t137 = (v5857 * v5817)
  t138 = (v5864 ^ v5813)
  t139 = (v5875 ^ v5868)
  t140 = (v5886 ^ v5884)
  t141 = (v5888 * v5884)
  t142 = (v5899 >> 0x3c)
  t143 = (v5908 >> 0x20)
  t144 = (v5910 >> (zext<64>(extract<7:0>(v5901)) & 0x3f))
  t145 = (v5917 ^ v5895)
  t146 = (v5924 * v5884)
  t147 = (v5931 ^ v5813)
  t148 = (v5944 ^ v5942)
  t149 = (v5946 * v5942)
  t150 = (v5957 >> 0x3c)
  t151 = (v5966 >> 0x20)
  t152 = (v5968 >> (zext<64>(extract<7:0>(v5959)) & 0x3f))
  t153 = (v5982 ^ v5935)
  t154 = (v5984 | v5877)
  t155 = (v5975 ^ v5953)
  t156 = (v5998 * v5942)
  t157 = (v6005 ^ v5813)
  t158 = (v6016 ^ v6009)
  t159 = (v6018 | v5991)
  t160 = concat(0x0, ((v6084 == 1) ? 0x1 : 0x0))
  t161 = (v6090 ^ v6088)
  t162 = (v6092 * v6088)
  t163 = (v6103 >> 0x3c)
  t164 = (v6112 >> 0x20)
  t165 = (v6114 >> (zext<64>(extract<7:0>(v6105)) & 0x3f))
  t166 = (v6121 ^ v6099)
  t167 = (v6128 * v6088)
  t168 = (v6135 ^ v5813)
  t169 = (v6139 - v5294)
  t170 = (v6146 - v6154)
  t171 = (v6180 + v6172)
  t172 = (v6268 + v4802)
  t173 = (v6276 * v6284)
  t174 = (v6266 - v6286)
  t175 = (v6330 + v6322)
  t176 = (v6322 + v6257)
  t177 = (v6257 - v5294)
  t178 = (v6359 - v6154)
  t179 = (v6415 + v6407)
  t180 = (v6490 - v6492)
  t181 = (v6483 - v6508)
  t182 = (v6524 + v6516)
  t183 = (v6572 * v6284)
  t184 = (v6578 + v6574)
  t185 = (v6602 + v6594)
  t186 = (v6594 - v6614)
  t187 = (v6637 + v6629)
  t188 = (v6672 + v6664)
  t189 = (v6705 + v6697)
  t190 = (v6816 - v6818)
  t191 = (v6820 * v3260)
  t192 = (v6818 + v6828)
  t193 = (v6809 - v6832)
  t194 = (v6848 + v6840)
  t195 = (v6864 - v6832)
  t196 = (v6876 + v6866)
  t197 = (v6898 + v6894)
  t198 = (v6862 - v6906)
  t199 = (v6866 + v3381)
  t200 = (v6930 - v6894)
  t201 = (v6938 + v6894)
  t202 = (v7012 + v7004)
  t203 = zext<?>(v7049)
  t204 = zext<?>(v7057)
  t205 = zext<?>(v7086)
  t206 = zext<?>(v7107)
  t207 = zext<?>(v7143)
  t208 = zext<?>(v7151)
  t209 = (v6332 + v5210)
  t210 = zext<?>(v7178)
  t211 = (v7183 * v7179)
  t212 = (v7189 * v7179)
  t213 = (v7197 + v7191)
  t214 = (v7205 * v7171)
  t215 = (v7185 + v7213)
  t216 = (v7191 - v7213)
  t217 = (v7233 + v7225)
  t218 = (v7377 - v7249)
  t219 = (v7389 + v7381)
  t220 = (v7409 + v7401)
  t221 = (v7439 + v7431)
  t222 = (v7451 + v7459)
  t223 = (v7225 + v3329)
  t224 = (v7217 + v7243)
  t225 = (v7497 - v7243)
  t226 = (v7581 + v7573)
  t227 = (v7623 + v6614)
  t228 = (v7671 + v7663)
  t229 = (v7673 + v6440)
  t230 = (v7833 * v7831)
  t231 = (v7839 >> 0x20)
  t232 = (v7848 >> 0x3c)
  t233 = (v7841 >> (zext<64>(extract<7:0>(v7850)) & 0x3f))
  t234 = (v7857 ^ v7835)
  t235 = (v7864 * v7831)
  t236 = (v7871 ^ v7731)
  t237 = (v7882 * v7875)
  t238 = (v7888 ^ v7884)
  t239 = (v7897 * v7875)
  t240 = (v7903 ^ v7899)
  t241 = (v7912 * v7875)
  t242 = (v7918 ^ v7914)
  t243 = (v7927 * v7875)
  t244 = (v7933 ^ v7929)
  t245 = (v7952 * v7829)
  t246 = extract<127:64>((zext<?>(v7952) * zext<?>(v7829)))
  t247 = extract<63:0>(bvudiv(concat(v7955, v7954), zext<?>(v7920)))
  t248 = extract<63:0>(bvurem(concat(v7955, v7954), zext<?>(v7920)))
  t249 = (v7972 * v7829)
  t250 = extract<127:64>((zext<?>(v7972) * zext<?>(v7829)))
  t251 = (v7991 >> (zext<64>(extract<7:0>(v7890)) & 0x3f))
  t252 = extract<63:0>(bvudiv(concat(v8000, v7974), zext<?>(v7920)))
  t253 = extract<63:0>(bvurem(concat(v8000, v7974), zext<?>(v7920)))
  t254 = zext<?>(v8075)
  t255 = (0x27 + v9742)
  t256 = (v9748 & v9746)
  t257 = (v9744 | v9757)
  t258 = (v9766 - v9759)
  t259 = (v9768 - 0x1)
  t260 = (v9776 & v9746)
  t261 = (v9790 >> 0x2a)
  t262 = concat(0x0, ((v9808 == 1) ? 0x1 : 0x0))
  t263 = (0x7 + v9742)
  t264 = (v9816 & v9746)
  t265 = zext<?>(v9833)
  t266 = -(v9759)
  t267 = (v9842 + v9742)
  t268 = (v9850 + 0x7)
  t269 = (v9858 & v9746)
  t270 = zext<?>(v9883)
  t271 = zext<?>(v9902)
  t272 = (v9903 << 0x2a)
  t273 = (v9911 | v9783)
  t274 = (v9884 << 0x2a)
  t275 = (v10083 | v9868)
  t276 = (v10236 - v9925)
  t277 = (v10267 ^ v10265)
  t278 = (v10269 * v10265)
  t279 = (v10280 >> 0x3c)
  t280 = (v10289 >> 0x20)
  t281 = (v10291 >> (zext<64>(extract<7:0>(v10282)) & 0x3f))
  t282 = (v10298 ^ v10276)
  t283 = (v10332 * v10265)
  t284 = (v10345 ^ v10343)
  t285 = (v10347 * v10343)
  t286 = (v10358 >> 0x3c)
  t287 = (v10367 >> 0x20)
  t288 = (v10369 >> (zext<64>(extract<7:0>(v10360)) & 0x3f))
  t289 = (v10376 ^ v10354)
  t290 = (v10383 * v10343)
  t291 = (v10339 ^ v10390)
  t292 = (v10431 ^ v10429)
  t293 = (v10433 * v10429)
  t294 = (v10444 >> 0x3c)
  t295 = (v10453 >> 0x20)
  t296 = (v10455 >> (zext<64>(extract<7:0>(v10446)) & 0x3f))
  t297 = (v10421 + v10412)
  t298 = (v10462 ^ v10440)
  t299 = (v10477 * v10429)
  t300 = (v10484 ^ v10390)
  t301 = (v10497 ^ v10495)
  t302 = (v10499 * v10495)
  t303 = (v10510 >> 0x3c)
  t304 = (v10519 >> 0x20)
  t305 = (v10521 >> (zext<64>(extract<7:0>(v10512)) & 0x3f))
  t306 = (v10535 ^ v10488)
  t307 = (v10528 ^ v10506)
  t308 = (v10544 * v10495)
  t309 = (v10551 ^ v10390)
  t310 = (v10562 ^ v10555)
  t311 = (v10564 | v10537)
  t312 = concat(extract<63:8>(v10577), ((v10582 == 1) ? 0x1 : 0x0))
  t313 = (v10588 ^ v10586)
  t314 = (v10590 * v10586)
  t315 = (v10601 >> 0x3c)
  t316 = (v10610 >> 0x20)
  t317 = (v10612 >> (zext<64>(extract<7:0>(v10603)) & 0x3f))
  t318 = (v10619 ^ v10597)
  t319 = (v10626 * v10586)
  t320 = (v10633 ^ v10390)
  t321 = concat(0x0, (0x1 & ((v10582 == 1) ? 0x1 : 0x0)))
  t322 = concat(0x0, ((v10668 == 1) ? 0x1 : 0x0))
  t323 = (v10706 ^ v10704)
  t324 = (v10708 * v10704)
  t325 = (v10719 >> 0x3c)
  t326 = (v10728 >> 0x20)
  t327 = (v10730 >> (zext<64>(extract<7:0>(v10721)) & 0x3f))
  t328 = zext<?>(v10745)
  t329 = zext<?>(v10748)
  t330 = (v10737 ^ v10715)
  t331 = (v10769 * v10704)
  t332 = (v10782 ^ v10780)
  t333 = (v10784 * v10780)
  t334 = (v10795 >> 0x3c)
  t335 = (v10804 >> 0x20)
  t336 = (v10806 >> (zext<64>(extract<7:0>(v10797)) & 0x3f))
  t337 = (v10813 ^ v10791)
  t338 = (v10820 * v10780)
  t339 = (v10827 ^ v10776)
  t340 = (v10840 ^ v10838)
  t341 = (v10842 * v10838)
  t342 = (v10853 >> 0x3c)
  t343 = (v10862 >> 0x20)
  t344 = (v10864 >> (zext<64>(extract<7:0>(v10855)) & 0x3f))
  t345 = (v10878 ^ v10831)
  t346 = (v10871 ^ v10849)
  t347 = (v10887 * v10838)
  t348 = (v10894 ^ v10776)
  t349 = (v10905 ^ v10898)
  t350 = (v10469 * v10756)
  t351 = (v10408 - v10914)
  t352 = (v10963 + v10955)
  t353 = (v10907 | v10880)
  t354 = concat(0x0, ((v10982 == 1) ? 0x1 : 0x0))
  t355 = (v10999 ^ v10997)
  t356 = (v11001 * v10997)
  t357 = (v11012 >> 0x3c)
  t358 = (v11021 >> 0x20)
  t359 = (v11023 >> (zext<64>(extract<7:0>(v11014)) & 0x3f))
  t360 = (v11030 ^ v11008)
  t361 = (v11052 * v10997)
  t362 = (v11059 ^ v10776)
  t363 = (v11079 ^ v11072)
  t364 = concat(0x0, ((v11086 == 1) ? 0x1 : 0x0))
  t365 = (v9866 ^ v11125)
  t366 = (v11127 * v11125)
  t367 = (v11138 >> 0x3c)
  t368 = (v11147 >> 0x20)
  t369 = (v11149 >> (zext<64>(extract<7:0>(v11140)) & 0x3f))
  t370 = (v11156 ^ v11134)
  t371 = (v11163 * v11125)
  t372 = (v11170 ^ v10776)
  t373 = (v10955 + v11174)
  t374 = (v11213 + v11205)
  t375 = (v11248 + v11240)
  t376 = (v11653 + v10955)
  t377 = (v11692 + v11684)
  t378 = (v11702 + v10914)
  t379 = (v11734 + v11726)
  t380 = (v11792 | v11794)
  t381 = (v11782 * v11796)
  t382 = (v11817 - v11807)
  t383 = (v11834 + v11824)
  t384 = (v11861 - v11832)
  t385 = zext<?>(v11919)
  t386 = (v11944 - v11936)
  t387 = (v11954 * v11946)
  t388 = (v11962 - v11936)
  t389 = (v11936 + v11956)
  t390 = (v11964 - v11956)
  t391 = (v11946 - v11956)
  t392 = (v12050 - v11859)
  t393 = (v12052 * v11796)
  t394 = (v12060 + v11859)
  t395 = (v12072 - v12064)
  t396 = (v12088 - v12064)
  t397 = (v12086 - v11960)
  t398 = concat(extract<63:8>(v12031), 0x1)
  t399 = (v12147 | v10977)
  t400 = concat(extract<63:8>(v12149), ((v12154 == 0) ? 0x1 : 0x0))
  t401 = concat(extract<63:8>(v12149), (((v12154 == 0) ? 0x1 : 0x0) | 0x1))
  t402 = concat(extract<63:8>(v12149), ((((v12154 == 0) ? 0x1 : 0x0) | 0x1) & 0x99))
  t403 = zext<?>(v12173)
  t404 = (v12176 * v12134)
  t405 = (v12194 + v11960)
  t406 = (v12562 - v12540)
  t407 = (v12564 * v12555)
  t408 = (v12576 - v12540)
  t409 = (v12578 - v12572)
  t410 = (v12572 + v12540)
  t411 = zext<?>(v12627)
  t412 = zext<?>(v12630)
  t413 = zext<?>(v12640)
  t414 = zext<?>(v12643)
  t415 = (v12651 >> 0x18)
  t416 = zext<?>(v12660)
  t417 = zext<?>(v12668)
  t418 = zext<?>(v12676)
  t419 = zext<?>(v12684)
  t420 = zext<?>(v12692)
  t421 = zext<?>(v12700)
  t422 = zext<?>(v12708)
  t423 = zext<?>(v12716)
  t424 = zext<?>(v12724)
  t425 = zext<?>(v12727)
  t426 = zext<?>(v12735)
  t427 = zext<?>(v12743)
  t428 = zext<?>(v12775)
  t429 = zext<?>(v12791)
  t430 = zext<?>(v12817)
  t431 = zext<?>(v12825)
  t432 = (v12844 << 0x19)
  t433 = zext<?>(v12877)
  t434 = zext<?>(v12885)
  t435 = zext<?>(v12902)
  t436 = concat(extract<63:16>(v12903), (extract<15:0>(v12902) + zext<?>(v12937)))
  t437 = zext<?>(v12951)
  t438 = (v12952 << 0x32)
  t439 = zext<?>(v12976)
  t440 = (v12870 & v12985)
  t441 = (v12987 | v12960)
  t442 = (v13001 & v12994)
  t443 = (v12994 >> 0x26)
  t444 = zext<?>(v13017)
  t445 = (v13010 * v13022)
  t446 = extract<127:64>((zext<?>(v13010) * 0x638d4c000000000))
  t447 = (v13035 * v13033)
  t448 = extract<127:64>((zext<?>(v13035) * 0xa824216d5818e353))
  t449 = zext<?>(v13042)
  t450 = zext<?>(v13051)
  t451 = (v13037 + v13029)
  t452 = zext<?>(v13068)
  t453 = zext<?>(v13079)
  t454 = zext<?>(v13082)
  t455 = zext<?>(v13090)
  t456 = zext<?>(v13099)
  t457 = zext<?>(v13102)
  t458 = zext<?>(v13110)
  t459 = zext<?>(v13119)
  t460 = zext<?>(v13122)
  t461 = zext<?>(v13131)
  t462 = (v13139 >> 0x19)
  t463 = (v13148 >> 0x18)
  t464 = zext<?>(v13157)
  t465 = concat(0x0, ((v13174 == 1) ? 0x1 : 0x0))
  t466 = concat(0x0, (((~(v13191) & ~(v13195)) == 1) ? 0x1 : 0x0))
  t467 = zext<?>(v13199)
  t468 = zext<?>(v13210)
  t469 = zext<?>(v13215)
  t470 = zext<?>(v13223)
  t471 = zext<?>(v13232)
  t472 = zext<?>(v13243)
  t473 = (v13233 << 0x19)
  t474 = (v13251 | v13132)
  t475 = zext<?>(v13265)
  t476 = (v13273 >> 0x32)
  t477 = zext<?>(v13282)
  t478 = (v13060 >> 0x31)
  t479 = zext<?>(v13297)
  t480 = concat(0x0, ((v13317 == 1) ? 0x1 : 0x0))
  t481 = zext<?>(v13321)
  t482 = concat(0x0, ((v13338 == 1) ? 0x1 : 0x0))
  t483 = zext<?>(v13346)
  t484 = concat(0x0, (((~(v13363) & ~(v13367)) == 1) ? 0x1 : 0x0))
  t485 = zext<?>(v13449)
  t486 = zext<?>(v13457)
  t487 = concat(0x0, ((v13478 == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v13482)
  t489 = zext<?>(v13490)
  t490 = zext<?>(v13498)
  t491 = zext<?>(v13506)
  t492 = zext<?>(v13515)
  t493 = (v13258 & v13524)
  t494 = zext<?>(v13533)
  t495 = (v13534 << 0x32)
  t496 = (v13526 | v13542)
  t497 = (v12625 - v13549)
  t498 = (v13583 * v13576)
  t499 = (v13595 - v13549)
  t500 = (v13591 + v13549)
  t501 = (v13597 - v13591)
  t502 = zext<?>(v13664)
  t503 = (v13665 ^ v13632)
  t504 = (v13669 - v13605)
  t505 = (v13642 - v13725)
  t506 = (v13735 + v13727)
  t507 = (v13770 + v11174)
  t508 = (v13815 * v13574)
  t509 = (v13809 - v13823)
  t510 = (v13835 + v13827)
  t511 = (v13857 + v13849)
  t512 = (v13879 + v13871)
  t513 = (v13903 + v13901)
  t514 = (v13823 + v8933)
  t515 = (v13957 + v13949)
  t516 = (v13959 + v13371)
  t517 = extract<63:56>(v2059)
  t518 = extract<55:48>(v2059)
  t519 = extract<47:40>(v2059)
  t520 = extract<39:32>(v2059)
  t521 = extract<31:24>(v2059)
  t522 = extract<23:16>(v2059)
  t523 = extract<15:8>(v2059)
  t524 = extract<63:56>(v2050)
  t525 = extract<55:48>(v2050)
  t526 = extract<47:40>(v2050)
  t527 = extract<39:32>(v2050)
  t528 = extract<31:24>(v2050)
  t529 = extract<23:16>(v2050)
  t530 = extract<15:8>(v2050)
  t531 = extract<63:56>(v2056)
  t532 = extract<55:48>(v2056)
  t533 = extract<47:40>(v2056)
  t534 = extract<39:32>(v2056)
  t535 = extract<31:24>(v2056)
  t536 = extract<23:16>(v2056)
  t537 = extract<15:8>(v2056)
  t538 = extract<63:56>(v2048)
  t539 = extract<55:48>(v2048)
  t540 = extract<47:40>(v2048)
  t541 = extract<39:32>(v2048)
  t542 = extract<31:24>(v2048)
  t543 = extract<23:16>(v2048)
  t544 = extract<15:8>(v2048)
  t545 = extract<63:56>(v2049)
  t546 = extract<55:48>(v2049)
  t547 = extract<47:40>(v2049)
  t548 = extract<39:32>(v2049)
  t549 = extract<31:24>(v2049)
  t550 = extract<23:16>(v2049)
  t551 = extract<15:8>(v2049)
  t552 = extract<63:56>(v2055)
  t553 = extract<55:48>(v2055)
  t554 = extract<47:40>(v2055)
  t555 = extract<39:32>(v2055)
  t556 = extract<31:24>(v2055)
  t557 = extract<23:16>(v2055)
  t558 = extract<15:8>(v2055)
  t559 = extract<63:56>(v2054)
  t560 = extract<55:48>(v2054)
  t561 = extract<47:40>(v2054)
  t562 = extract<39:32>(v2054)
  t563 = extract<31:24>(v2054)
  t564 = extract<23:16>(v2054)
  t565 = extract<15:8>(v2054)
  t566 = extract<63:56>(v2051)
  t567 = extract<55:48>(v2051)
  t568 = extract<47:40>(v2051)
  t569 = extract<39:32>(v2051)
  t570 = extract<31:24>(v2051)
  t571 = extract<23:16>(v2051)
  t572 = extract<15:8>(v2051)
  t573 = extract<63:56>(v2247)
  t574 = extract<55:48>(v2247)
  t575 = extract<47:40>(v2247)
  t576 = extract<39:32>(v2247)
  t577 = extract<31:24>(v2247)
  t578 = extract<23:16>(v2247)
  t579 = extract<15:8>(v2247)
  t580 = extract<63:56>(v2058)
  t581 = extract<55:48>(v2058)
  t582 = extract<47:40>(v2058)
  t583 = extract<39:32>(v2058)
  t584 = extract<31:24>(v2058)
  t585 = extract<23:16>(v2058)
  t586 = extract<15:8>(v2058)
  t587 = extract<63:56>(v2053)
  t588 = extract<55:48>(v2053)
  t589 = extract<47:40>(v2053)
  t590 = extract<39:32>(v2053)
  t591 = extract<31:24>(v2053)
  t592 = extract<23:16>(v2053)
  t593 = extract<15:8>(v2053)
  t594 = extract<63:56>(v2057)
  t595 = extract<55:48>(v2057)
  t596 = extract<47:40>(v2057)
  t597 = extract<39:32>(v2057)
  t598 = extract<31:24>(v2057)
  t599 = extract<23:16>(v2057)
  t600 = extract<15:8>(v2057)
  t601 = extract<63:56>(v2805)
  t602 = extract<55:48>(v2805)
  t603 = extract<47:40>(v2805)
  t604 = extract<39:32>(v2805)
  t605 = extract<31:24>(v2805)
  t606 = extract<23:16>(v2805)
  t607 = extract<15:8>(v2805)
  t608 = extract<63:56>(v3082)
  t609 = extract<55:48>(v3082)
  t610 = extract<47:40>(v3082)
  t611 = extract<39:32>(v3082)
  t612 = extract<31:24>(v3082)
  t613 = extract<23:16>(v3082)
  t614 = extract<15:8>(v3082)
  t615 = (v3238 - v3245)
  t616 = (extract<31:0>(v3257) & extract<31:0>(v3185))
  t617 = extract<63:56>(v3260)
  t618 = extract<55:48>(v3260)
  t619 = extract<47:40>(v3260)
  t620 = extract<39:32>(v3260)
  t621 = extract<31:24>(v3259)
  t622 = extract<23:16>(v3259)
  t623 = extract<15:8>(v3259)
  t624 = extract<63:56>(v3284)
  t625 = extract<55:48>(v3284)
  t626 = extract<47:40>(v3284)
  t627 = extract<39:32>(v3284)
  t628 = extract<31:24>(v3284)
  t629 = extract<23:16>(v3284)
  t630 = extract<15:8>(v3284)
  t631 = extract<63:56>(v3316)
  t632 = extract<55:48>(v3316)
  t633 = extract<47:40>(v3316)
  t634 = extract<39:32>(v3316)
  t635 = extract<31:24>(v3316)
  t636 = extract<23:16>(v3316)
  t637 = extract<15:8>(v3316)
  t638 = extract<63:56>(v3329)
  t639 = extract<55:48>(v3329)
  t640 = extract<47:40>(v3329)
  t641 = extract<39:32>(v3329)
  t642 = extract<31:24>(v3329)
  t643 = extract<23:16>(v3329)
  t644 = extract<15:8>(v3329)
  t645 = extract<63:56>(v3355)
  t646 = extract<55:48>(v3355)
  t647 = extract<47:40>(v3355)
  t648 = extract<39:32>(v3355)
  t649 = extract<31:24>(v3355)
  t650 = extract<23:16>(v3355)
  t651 = extract<15:8>(v3355)
  t652 = extract<31:0>(v3400)
  t653 = (v3404 & 0x3ffffffc)
  t654 = (v3415 & 0x3fffffff)
  t655 = extract<31:0>(v3439)
  t656 = (v3446 & 0x3fffffff)
  t657 = (v3407 - v3420)
  t658 = extract<31:0>(v3472)
  t659 = extract<31:0>((v3475 + v3439))
  t660 = (v3483 & 0x3fffffff)
  t661 = (v3449 - v3502)
  t662 = (v3474 & 0x3fffffff)
  t663 = ((((((~(v3466) & ~(v3470)) == 1) ? 0x1 : 0x0) & ((v3562 == 1) ? 0x1 : 0x0)) | (((~(v3549) & ~(v3553)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3532))
  t664 = zext<?>(v3588)
  t665 = (v3699 & 0x3fffffff)
  t666 = (v3407 - v3708)
  t667 = extract<31:0>(v3740)
  t668 = (extract<31:0>(v3439) + v3742)
  t669 = (0x3fffffff & v3751)
  t670 = (v3449 - v3760)
  t671 = (v3742 & 0x3fffffff)
  t672 = ((((((~(v3734) & ~(v3738)) == 1) ? 0x1 : 0x0) & ((v3812 == 1) ? 0x1 : 0x0)) | (((~(v3799) & ~(v3803)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3532))
  t673 = zext<?>(v3847)
  t674 = (extract<31:0>(v3329) * 0x8bde42ff)
  t675 = extract<63:56>(v4362)
  t676 = extract<55:48>(v4362)
  t677 = extract<47:40>(v4362)
  t678 = extract<39:32>(v4362)
  t679 = extract<31:24>(v4361)
  t680 = extract<23:16>(v4361)
  t681 = extract<15:8>(v4361)
  t682 = (v4361 & 0xfffff)
  t683 = (v4361 >> 0x14)
  t684 = extract<31:0>(v4517)
  t685 = (v4527 << 0x14)
  t686 = (v4536 | v4430)
  t687 = -(v4544)
  t688 = extract<31:24>(v4544)
  t689 = extract<23:16>(v4544)
  t690 = extract<15:8>(v4544)
  t691 = extract<63:56>(v4726)
  t692 = extract<55:48>(v4726)
  t693 = extract<47:40>(v4726)
  t694 = extract<39:32>(v4726)
  t695 = extract<31:24>(v4726)
  t696 = extract<23:16>(v4726)
  t697 = extract<15:8>(v4726)
  t698 = extract<63:56>(v4802)
  t699 = extract<55:48>(v4802)
  t700 = extract<47:40>(v4802)
  t701 = extract<39:32>(v4802)
  t702 = extract<31:24>(v4802)
  t703 = extract<23:16>(v4802)
  t704 = extract<15:8>(v4802)
  t705 = extract<63:56>(v5011)
  t706 = extract<55:48>(v5011)
  t707 = extract<47:40>(v5011)
  t708 = extract<39:32>(v5011)
  t709 = extract<31:24>(v5011)
  t710 = extract<23:16>(v5011)
  t711 = extract<15:8>(v5011)
  t712 = extract<63:56>(v5485)
  t713 = extract<55:48>(v5485)
  t714 = extract<47:40>(v5485)
  t715 = extract<39:32>(v5485)
  t716 = extract<31:24>(v5485)
  t717 = extract<23:16>(v5485)
  t718 = extract<15:8>(v5485)
  t719 = extract<63:56>(v6053)
  t720 = extract<55:48>(v6053)
  t721 = extract<47:40>(v6053)
  t722 = extract<39:32>(v6053)
  t723 = extract<31:24>(v6053)
  t724 = extract<23:16>(v6053)
  t725 = extract<15:8>(v6053)
  t726 = extract<63:56>(v6286)
  t727 = extract<55:48>(v6286)
  t728 = extract<47:40>(v6286)
  t729 = extract<39:32>(v6286)
  t730 = extract<31:24>(v6286)
  t731 = extract<23:16>(v6286)
  t732 = extract<15:8>(v6286)
  t733 = extract<63:56>(v6322)
  t734 = extract<55:48>(v6322)
  t735 = extract<47:40>(v6322)
  t736 = extract<39:32>(v6322)
  t737 = extract<31:24>(v6322)
  t738 = extract<23:16>(v6322)
  t739 = extract<15:8>(v6322)
  t740 = extract<63:56>(v6440)
  t741 = extract<55:48>(v6440)
  t742 = extract<47:40>(v6440)
  t743 = extract<39:32>(v6440)
  t744 = extract<31:24>(v6440)
  t745 = extract<23:16>(v6440)
  t746 = extract<15:8>(v6440)
  t747 = extract<63:56>(v6614)
  t748 = extract<55:48>(v6614)
  t749 = extract<47:40>(v6614)
  t750 = extract<39:32>(v6614)
  t751 = extract<31:24>(v6614)
  t752 = extract<23:16>(v6614)
  t753 = extract<15:8>(v6614)
  t754 = extract<63:56>(v6783)
  t755 = extract<55:48>(v6783)
  t756 = extract<47:40>(v6783)
  t757 = extract<39:32>(v6783)
  t758 = extract<31:24>(v6783)
  t759 = extract<23:16>(v6783)
  t760 = extract<15:8>(v6783)
  t761 = (v4361 << 0xd)
  t762 = (v7049 ^ v4361)
  t763 = (v7057 >> 0x7)
  t764 = extract<63:56>(v7026)
  t765 = extract<55:48>(v7026)
  t766 = extract<47:40>(v7026)
  t767 = extract<39:32>(v7026)
  t768 = extract<31:24>(v7026)
  t769 = extract<23:16>(v7026)
  t770 = extract<15:8>(v7026)
  t771 = (v7086 ^ v7057)
  t772 = (v7107 << 0x11)
  t773 = (v7143 ^ v7107)
  t774 = extract<63:56>(v7525)
  t775 = extract<55:48>(v7525)
  t776 = extract<47:40>(v7525)
  t777 = extract<39:32>(v7525)
  t778 = extract<31:24>(v7525)
  t779 = extract<23:16>(v7525)
  t780 = extract<15:8>(v7525)
  t781 = extract<63:56>(v7546)
  t782 = extract<55:48>(v7546)
  t783 = extract<47:40>(v7546)
  t784 = extract<39:32>(v7546)
  t785 = extract<31:24>(v7546)
  t786 = extract<23:16>(v7546)
  t787 = extract<15:8>(v7546)
  t788 = extract<63:56>(v7591)
  t789 = extract<55:48>(v7591)
  t790 = extract<47:40>(v7591)
  t791 = extract<39:32>(v7591)
  t792 = extract<31:24>(v7591)
  t793 = extract<23:16>(v7591)
  t794 = extract<15:8>(v7591)
  t795 = extract<63:56>(v7757)
  t796 = extract<55:48>(v7757)
  t797 = extract<47:40>(v7757)
  t798 = extract<39:32>(v7757)
  t799 = extract<31:24>(v7757)
  t800 = extract<23:16>(v7757)
  t801 = extract<15:8>(v7757)
  t802 = extract<63:56>(v7749)
  t803 = extract<55:48>(v7749)
  t804 = extract<47:40>(v7749)
  t805 = extract<39:32>(v7749)
  t806 = extract<31:24>(v7749)
  t807 = extract<23:16>(v7749)
  t808 = extract<15:8>(v7749)
  t809 = (v7905 & v7890)
  t810 = (v7905 - v7935)
  t811 = extract<63:56>(bvurem(concat(v7955, v7954), zext<?>(v7920)))
  t812 = extract<55:48>(bvurem(concat(v7955, v7954), zext<?>(v7920)))
  t813 = extract<47:40>(bvurem(concat(v7955, v7954), zext<?>(v7920)))
  t814 = extract<39:32>(bvurem(concat(v7955, v7954), zext<?>(v7920)))
  t815 = extract<31:24>(bvurem(concat(v7955, v7954), zext<?>(v7920)))
  t816 = extract<23:16>(bvurem(concat(v7955, v7954), zext<?>(v7920)))
  t817 = extract<15:8>(bvurem(concat(v7955, v7954), zext<?>(v7920)))
  t818 = extract<63:56>(zext<?>(v8075))
  t819 = extract<55:48>(zext<?>(v8075))
  t820 = extract<47:40>(zext<?>(v8075))
  t821 = extract<39:32>(zext<?>(v8075))
  t822 = extract<31:24>(zext<?>(v8075))
  t823 = extract<23:16>(zext<?>(v8075))
  t824 = extract<15:8>(v8075)
  t825 = extract<63:56>(v8087)
  t826 = extract<55:48>(v8087)
  t827 = extract<47:40>(v8087)
  t828 = extract<39:32>(v8087)
  t829 = extract<31:24>(v8087)
  t830 = extract<23:16>(v8087)
  t831 = extract<63:56>(bvurem(concat(v8000, v7974), zext<?>(v7920)))
  t832 = extract<55:48>(bvurem(concat(v8000, v7974), zext<?>(v7920)))
  t833 = extract<47:40>(bvurem(concat(v8000, v7974), zext<?>(v7920)))
  t834 = extract<39:32>(bvurem(concat(v8000, v7974), zext<?>(v7920)))
  t835 = extract<31:24>(bvurem(concat(v8000, v7974), zext<?>(v7920)))
  t836 = extract<23:16>(bvurem(concat(v8000, v7974), zext<?>(v7920)))
  t837 = extract<15:8>(bvurem(concat(v8000, v7974), zext<?>(v7920)))
  t838 = extract<63:56>(v8026)
  t839 = extract<55:48>(v8026)
  t840 = extract<47:40>(v8026)
  t841 = extract<39:32>(v8026)
  t842 = extract<31:24>(v8026)
  t843 = extract<23:16>(v8026)
  t844 = extract<15:8>(v8026)
  t845 = extract<63:56>(v7890)
  t846 = extract<55:48>(v7890)
  t847 = extract<47:40>(v7890)
  t848 = extract<39:32>(v7890)
  t849 = extract<31:24>(v7890)
  t850 = extract<23:16>(v7890)
  t851 = extract<15:8>(v7890)
  t852 = extract<63:56>(v7920)
  t853 = extract<55:48>(v7920)
  t854 = extract<47:40>(v7920)
  t855 = extract<39:32>(v7920)
  t856 = extract<31:24>(v7920)
  t857 = extract<23:16>(v7920)
  t858 = extract<15:8>(v7920)
  t859 = extract<63:56>(v7737)
  t860 = extract<55:48>(v7737)
  t861 = extract<47:40>(v7737)
  t862 = extract<39:32>(v7737)
  t863 = extract<31:24>(v7737)
  t864 = extract<23:16>(v7737)
  t865 = extract<15:8>(v7737)
  t866 = extract<63:56>(v7741)
  t867 = extract<55:48>(v7741)
  t868 = extract<47:40>(v7741)
  t869 = extract<39:32>(v7741)
  t870 = extract<31:24>(v7741)
  t871 = extract<23:16>(v7741)
  t872 = extract<15:8>(v7741)
  t873 = extract<63:56>(v8225)
  t874 = extract<55:48>(v8225)
  t875 = extract<47:40>(v8225)
  t876 = extract<39:32>(v8225)
  t877 = extract<31:24>(v8225)
  t878 = extract<23:16>(v8225)
  t879 = extract<15:8>(v8225)
  t880 = extract<63:56>(v8032)
  t881 = extract<55:48>(v8032)
  t882 = extract<47:40>(v8032)
  t883 = extract<39:32>(v8032)
  t884 = extract<31:24>(v8032)
  t885 = extract<23:16>(v8032)
  t886 = extract<15:8>(v8032)
  t887 = extract<63:56>(v7761)
  t888 = extract<55:48>(v7761)
  t889 = extract<47:40>(v7761)
  t890 = extract<39:32>(v7761)
  t891 = extract<31:24>(v7761)
  t892 = extract<23:16>(v7761)
  t893 = extract<15:8>(v7761)
  t894 = extract<63:56>(v7771)
  t895 = extract<55:48>(v7771)
  t896 = extract<47:40>(v7771)
  t897 = extract<39:32>(v7771)
  t898 = extract<31:24>(v7771)
  t899 = extract<23:16>(v7771)
  t900 = extract<15:8>(v7771)
  t901 = extract<63:56>(v8021)
  t902 = extract<55:48>(v8021)
  t903 = extract<47:40>(v8021)
  t904 = extract<39:32>(v8021)
  t905 = extract<31:24>(v8021)
  t906 = extract<23:16>(v8021)
  t907 = extract<15:8>(v8021)
  t908 = extract<63:56>(v8965)
  t909 = extract<55:48>(v8965)
  t910 = extract<47:40>(v8965)
  t911 = extract<39:32>(v8965)
  t912 = extract<31:24>(v8965)
  t913 = extract<23:16>(v8965)
  t914 = extract<15:8>(v8965)
  t915 = extract<63:56>(v8991)
  t916 = extract<55:48>(v8991)
  t917 = extract<47:40>(v8991)
  t918 = extract<39:32>(v8991)
  t919 = extract<31:24>(v8991)
  t920 = extract<23:16>(v8991)
  t921 = extract<15:8>(v8991)
  t922 = extract<63:56>(v9030)
  t923 = extract<55:48>(v9030)
  t924 = extract<47:40>(v9030)
  t925 = extract<39:32>(v9030)
  t926 = extract<31:24>(v9030)
  t927 = extract<23:16>(v9030)
  t928 = extract<15:8>(v9030)
  t929 = extract<63:56>(v9056)
  t930 = extract<55:48>(v9056)
  t931 = extract<47:40>(v9056)
  t932 = extract<39:32>(v9056)
  t933 = extract<31:24>(v9056)
  t934 = extract<23:16>(v9056)
  t935 = extract<15:8>(v9056)
  t936 = extract<63:56>(v9069)
  t937 = extract<55:48>(v9069)
  t938 = extract<47:40>(v9069)
  t939 = extract<39:32>(v9069)
  t940 = extract<31:24>(v9069)
  t941 = extract<23:16>(v9069)
  t942 = extract<15:8>(v9069)
  t943 = (v9750 - 0x27)
  t944 = (v9818 - v9757)
  t945 = ((extract<31:0>(v9814) + extract<31:0>(v9792)) + zext<?>(v9827))
  t946 = (v9818 - v9868)
  t947 = (v9833 - zext<?>(v9877))
  t948 = (v9783 - v9868)
  t949 = ((v9883 + 0xffffffff) + zext<?>(v9894))
  t950 = extract<63:56>(v9918)
  t951 = extract<55:48>(v9918)
  t952 = extract<47:40>(v9918)
  t953 = extract<39:32>(v9918)
  t954 = extract<31:24>(v9918)
  t955 = extract<23:16>(v9918)
  t956 = extract<15:8>(v9918)
  t957 = extract<63:56>(v10090)
  t958 = extract<55:48>(v10090)
  t959 = extract<47:40>(v10090)
  t960 = extract<39:32>(v10090)
  t961 = extract<31:24>(v10090)
  t962 = extract<23:16>(v10090)
  t963 = extract<15:8>(v10090)
  t964 = extract<63:56>(v10246)
  t965 = extract<55:48>(v10246)
  t966 = extract<47:40>(v10246)
  t967 = extract<39:32>(v10246)
  t968 = extract<31:24>(v10246)
  t969 = extract<23:16>(v10246)
  t970 = extract<15:8>(v10246)
  t971 = (v10637 - v10653)
  t972 = (0x1 & ((v10582 == 1) ? 0x1 : 0x0))
  t973 = zext<?>(v10744)
  t974 = (extract<31:0>(v10702) & v10745)
  t975 = extract<63:56>(v10749)
  t976 = extract<55:48>(v10749)
  t977 = extract<47:40>(v10749)
  t978 = extract<39:32>(v10749)
  t979 = extract<31:24>(v10748)
  t980 = extract<23:16>(v10748)
  t981 = extract<15:8>(v10748)
  t982 = extract<63:56>(v10914)
  t983 = extract<55:48>(v10914)
  t984 = extract<47:40>(v10914)
  t985 = extract<39:32>(v10914)
  t986 = extract<31:24>(v10914)
  t987 = extract<23:16>(v10914)
  t988 = extract<15:8>(v10914)
  t989 = extract<63:56>(v10977)
  t990 = extract<55:48>(v10977)
  t991 = extract<47:40>(v10977)
  t992 = extract<39:32>(v10977)
  t993 = extract<31:24>(v10977)
  t994 = extract<23:16>(v10977)
  t995 = extract<15:8>(v10977)
  t996 = extract<63:56>(v11081)
  t997 = extract<55:48>(v11081)
  t998 = extract<47:40>(v11081)
  t999 = extract<39:32>(v11081)
  t1000 = extract<31:24>(v11081)
  t1001 = extract<23:16>(v11081)
  t1002 = extract<15:8>(v11081)
  t1003 = extract<63:56>(v11174)
  t1004 = extract<55:48>(v11174)
  t1005 = extract<47:40>(v11174)
  t1006 = extract<39:32>(v11174)
  t1007 = extract<31:24>(v11174)
  t1008 = extract<23:16>(v11174)
  t1009 = extract<15:8>(v11174)
  t1010 = extract<63:56>(v10955)
  t1011 = extract<55:48>(v10955)
  t1012 = extract<47:40>(v10955)
  t1013 = extract<39:32>(v10955)
  t1014 = extract<31:24>(v10955)
  t1015 = extract<23:16>(v10955)
  t1016 = extract<15:8>(v10955)
  t1017 = extract<63:56>(v11622)
  t1018 = extract<55:48>(v11622)
  t1019 = extract<47:40>(v11622)
  t1020 = extract<39:32>(v11622)
  t1021 = extract<31:24>(v11622)
  t1022 = extract<23:16>(v11622)
  t1023 = extract<15:8>(v11622)
  t1024 = extract<63:56>(v11761)
  t1025 = extract<55:48>(v11761)
  t1026 = extract<47:40>(v11761)
  t1027 = extract<39:32>(v11761)
  t1028 = extract<31:24>(v11761)
  t1029 = extract<23:16>(v11761)
  t1030 = extract<15:8>(v11761)
  t1031 = extract<63:56>(v11898)
  t1032 = extract<55:48>(v11898)
  t1033 = extract<47:40>(v11898)
  t1034 = extract<39:32>(v11898)
  t1035 = extract<31:24>(v11898)
  t1036 = extract<23:16>(v11898)
  t1037 = extract<15:8>(v11898)
  t1038 = extract<31:0>(v11917)
  t1039 = extract<63:56>(v12031)
  t1040 = extract<55:48>(v12031)
  t1041 = extract<47:40>(v12031)
  t1042 = extract<39:32>(v12031)
  t1043 = extract<31:24>(v12031)
  t1044 = extract<23:16>(v12031)
  t1045 = extract<15:8>(v12031)
  t1046 = ((((v12154 == 0) ? 0x1 : 0x0) | 0x1) & 0x99)
  t1047 = zext<?>(v12172)
  t1048 = extract<63:56>(v12198)
  t1049 = extract<55:48>(v12198)
  t1050 = extract<47:40>(v12198)
  t1051 = extract<39:32>(v12198)
  t1052 = extract<31:24>(v12198)
  t1053 = extract<23:16>(v12198)
  t1054 = extract<15:8>(v12198)
  t1055 = extract<63:56>(v12606)
  t1056 = extract<55:48>(v12606)
  t1057 = extract<47:40>(v12606)
  t1058 = extract<39:32>(v12606)
  t1059 = extract<31:24>(v12606)
  t1060 = extract<23:16>(v12606)
  t1061 = extract<15:8>(v12606)
  t1062 = extract<31:0>(bvurem(concat(v7955, v7954), zext<?>(v7920)))
  t1063 = (v12627 & 0xff0000)
  t1064 = (v12640 & 0xfff)
  t1065 = (0xfff & extract<31:0>(v12653))
  t1066 = (v12660 << 0x8)
  t1067 = (v12630 >> 0x10)
  t1068 = (v12676 | v12668)
  t1069 = (extract<31:0>(v12653) << 0x8)
  t1070 = (v12692 & 0xfff00000)
  t1071 = (v12700 | v12684)
  t1072 = (v12643 << 0x8)
  t1073 = (v12724 << 0x8)
  t1074 = (v12727 & 0xf00000)
  t1075 = (v12735 | v12716)
  t1076 = (v12743 >> 0x1)
  t1077 = (v12743 - v12716)
  t1078 = (v12708 + zext<?>(v12785))
  t1079 = (v12791 << 0x17)
  t1080 = (v12817 | v12775)
  t1081 = (v12825 & 0x1ffffff)
  t1082 = (v12791 >> 0x2)
  t1083 = extract<31:0>(v12943)
  t1084 = -(extract<31:0>(v12870))
  t1085 = (extract<31:0>(v13010) * 0xb56)
  t1086 = (extract<95:64>((zext<?>(v13010) * 0x638d4c000000000)) + v13017)
  t1087 = (v12976 + extract<95:64>((zext<?>(v13035) * 0xa824216d5818e353)))
  t1088 = ((v13051 + v13042) + zext<?>(v13062))
  t1089 = extract<31:0>(v13060)
  t1090 = (v13079 & 0x460cb9)
  t1091 = (v13082 + v13082)
  t1092 = extract<31:0>((v13060 + v13077))
  t1093 = (v13099 & 0x1ffffff)
  t1094 = -(v13090)
  t1095 = extract<31:0>((v13060 + v13111))
  t1096 = (v13119 + 0x460cb9)
  t1097 = (v13122 & 0x1ffffff)
  t1098 = (extract<31:0>(v13150) & 0x9c4e30)
  t1099 = (v13102 - 0x460cb9)
  t1100 = (v13131 - v13102)
  t1101 = (extract<31:0>(v13141) + extract<31:0>(v13180))
  t1102 = extract<31:0>((v13200 + v13208))
  t1103 = (v13210 & 0x1ffffff)
  t1104 = (v13210 - v13157)
  t1105 = (v13223 - extract<31:0>(v13197))
  t1106 = (v13232 & 0x1ffffff)
  t1107 = (v13068 << 0xe)
  t1108 = (extract<31:0>(v13275) | v13265)
  t1109 = (extract<31:0>(v13290) & 0xd3a)
  t1110 = (v13199 & 0x1ffffff)
  t1111 = (extract<31:0>(v13319) & extract<31:0>(v13180))
  t1112 = (v13215 - 0x4e2718)
  t1113 = (extract<31:0>(v13344) | v13321)
  t1114 = (v13243 - v13215)
  t1115 = extract<63:56>(v13371)
  t1116 = extract<55:48>(v13371)
  t1117 = extract<47:40>(v13371)
  t1118 = extract<39:32>(v13371)
  t1119 = extract<31:24>(v13371)
  t1120 = extract<23:16>(v13371)
  t1121 = extract<15:8>(v13371)
  t1122 = extract<63:56>(v13384)
  t1123 = extract<55:48>(v13384)
  t1124 = extract<47:40>(v13384)
  t1125 = extract<39:32>(v13384)
  t1126 = extract<31:24>(v13384)
  t1127 = extract<23:16>(v13384)
  t1128 = extract<15:8>(v13384)
  t1129 = extract<63:56>(v13397)
  t1130 = extract<55:48>(v13397)
  t1131 = extract<47:40>(v13397)
  t1132 = extract<39:32>(v13397)
  t1133 = extract<31:24>(v13397)
  t1134 = extract<23:16>(v13397)
  t1135 = extract<15:8>(v13397)
  t1136 = extract<63:56>(v12118)
  t1137 = extract<55:48>(v12118)
  t1138 = extract<47:40>(v12118)
  t1139 = extract<39:32>(v12118)
  t1140 = extract<31:24>(v12118)
  t1141 = extract<23:16>(v12118)
  t1142 = extract<15:8>(v12118)
  t1143 = extract<63:56>(v13421)
  t1144 = extract<55:48>(v13421)
  t1145 = extract<47:40>(v13421)
  t1146 = extract<39:32>(v13421)
  t1147 = extract<31:24>(v13421)
  t1148 = extract<23:16>(v13421)
  t1149 = extract<15:8>(v13421)
  t1150 = extract<63:56>(v13434)
  t1151 = extract<55:48>(v13434)
  t1152 = extract<47:40>(v13434)
  t1153 = extract<39:32>(v13434)
  t1154 = extract<31:24>(v13434)
  t1155 = extract<23:16>(v13434)
  t1156 = extract<15:8>(v13434)
  t1157 = (v13157 | extract<31:0>(v13197))
  t1158 = -(v13449)
  t1159 = (v13457 & 0x1ffffff)
  t1160 = (extract<31:0>(v13480) & extract<31:0>(v13197))
  t1161 = (v13482 | extract<31:0>(v13447))
  t1162 = (v13490 | v13297)
  t1163 = (v13346 + v13282)
  t1164 = (v13506 - v13498)
  t1165 = (v13515 + 0x69d)
  t1166 = (0x71d3bc99 * extract<31:0>(v9056))
  t1167 = extract<63:56>(v13706)
  t1168 = extract<55:48>(v13706)
  t1169 = extract<47:40>(v13706)
  t1170 = extract<39:32>(v13706)
  t1171 = extract<31:24>(v13706)
  t1172 = extract<23:16>(v13706)
  t1173 = extract<15:8>(v13706)
  t1174 = extract<63:56>(v13749)
  t1175 = extract<55:48>(v13749)
  t1176 = extract<47:40>(v13749)
  t1177 = extract<39:32>(v13749)
  t1178 = extract<31:24>(v13749)
  t1179 = extract<23:16>(v13749)
  t1180 = extract<15:8>(v13749)
  t1181 = extract<63:56>(v13778)
  t1182 = extract<55:48>(v13778)
  t1183 = extract<47:40>(v13778)
  t1184 = extract<39:32>(v13778)
  t1185 = extract<31:24>(v13778)
  t1186 = extract<23:16>(v13778)
  t1187 = extract<15:8>(v13778)
  t1188 = extract<7:0>(v14057)
  t1189 = (0x2 * extract<7:0>(v14057))
  t1190 = (0x3 * extract<7:0>(v14057))
  t1191 = (0x4 * extract<7:0>(v14057))
  t1192 = (0x5 * extract<7:0>(v14057))
  t1193 = (0x6 * extract<7:0>(v14057))
  t1194 = (0x7 * extract<7:0>(v14057))
  t1195 = (0x8 * extract<7:0>(v14057))
  t1196 = (0x9 * extract<7:0>(v14057))
  t1197 = (0xa * extract<7:0>(v14057))
  t1198 = (0xb * extract<7:0>(v14057))
  t1199 = (0xc * extract<7:0>(v14057))
  t1200 = (0xd * extract<7:0>(v14057))
  t1201 = (0xe * extract<7:0>(v14057))
  t1202 = (0xf * extract<7:0>(v14057))
  t1203 = (0x10 * extract<7:0>(v14057))
  t1204 = (0x11 * extract<7:0>(v14057))
  t1205 = (0x12 * extract<7:0>(v14057))
  t1206 = (0x13 * extract<7:0>(v14057))
  t1207 = (0x14 * extract<7:0>(v14057))
  t1208 = (0x15 * extract<7:0>(v14057))
  t1209 = (0x16 * extract<7:0>(v14057))
  t1210 = (0x17 * extract<7:0>(v14057))
  t1211 = (0x18 * extract<7:0>(v14057))
  t1212 = (0x19 * extract<7:0>(v14057))
  t1213 = (0x1a * extract<7:0>(v14057))
  t1214 = (0x1b * extract<7:0>(v14057))
  t1215 = (0x1c * extract<7:0>(v14057))
  t1216 = (0x1d * extract<7:0>(v14057))
  t1217 = (0x1e * extract<7:0>(v14057))
  t1218 = (0x1f * extract<7:0>(v14057))
  t1219 = (0x20 * extract<7:0>(v14057))
  t1220 = (0x21 * extract<7:0>(v14057))
  t1221 = (0x22 * extract<7:0>(v14057))
  t1222 = (0x23 * extract<7:0>(v14057))
  t1223 = (0x24 * extract<7:0>(v14057))
  t1224 = (0x25 * extract<7:0>(v14057))
  t1225 = (0x26 * extract<7:0>(v14057))
  t1226 = (0x27 * extract<7:0>(v14057))
  t1227 = (0x28 * extract<7:0>(v14057))
  t1228 = (0x29 * extract<7:0>(v14057))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c3b09e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ac5aee: mov rbp, rsp
    rbp = v2783;

    // 0x180ac5af8: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180ac5afd: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x180ac5b43: mov r8, rdi
    r8 = v2876;

    // 0x180ac5b4a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180ac5b60: mov rcx, r9
    rcx = v2906;

    // 0x180ac5b73: imul rdx, r8
    rdx = v2926;

    // 0x180ac5b84: imul r8, rsi
    r8 = t1;

    // 0x180ac5b88: mov rdi, rsi
    rdi = v2805;

    // 0x180ac5b9c: mov r10, r8
    r10 = v2948;

    // 0x180ac5b9f: xor r10, rsi
    r10 = t2;

    // 0x180ac5ba2: imul r10, rsi
    r10 = t3;

    // 0x180ac5ba6: mov rcx, r10
    rcx = v2976;

    // 0x180ac5ba9: shr rcx, 0x3c
    rcx = t4;

    // 0x180ac5bad: mov r11, r10
    r11 = v2976;

    // 0x180ac5bb0: shr r11, 0x20
    r11 = t5;

    // 0x180ac5bb4: shr r11, cl
    r11 = t6;

    // 0x180ac5bba: xor r11, r10
    r11 = t7;

    // 0x180ac5bbd: imul r11, rsi
    r11 = t8;

    // 0x180ac5bcb: mov rsi, r8
    rsi = v2948;

    // 0x180ac5bce: xor rsi, rdx
    rsi = t9;

    // 0x180ac5bd1: imul rsi, rdx
    rsi = t10;

    // 0x180ac5bd5: mov rcx, rsi
    rcx = v3035;

    // 0x180ac5bd8: shr rcx, 0x3c
    rcx = t11;

    // 0x180ac5bdc: mov r10, rsi
    r10 = v3035;

    // 0x180ac5bdf: shr r10, 0x20
    r10 = t12;

    // 0x180ac5be3: shr r10, cl
    r10 = t13;

    // 0x180ac5be6: xor r10, rsi
    r10 = t14;

    // 0x180ac5be9: imul r10, rdx
    r10 = t15;

    // 0x180ac5bed: xor r10, r11
    r10 = t16;

    // 0x180ac5bf0: mov rbx, r11
    rbx = v3020;

    // 0x180ac5bfd: xor rsi, r10
    rsi = t17;

    // 0x180ac5c0a: mov r10, r8
    r10 = v2948;

    // 0x180ac5c0d: xor r10, rdx
    r10 = t18;

    // 0x180ac5c10: imul r10, rdx
    r10 = t19;

    // 0x180ac5c14: mov rcx, r10
    rcx = v3104;

    // 0x180ac5c17: shr rcx, 0x3c
    rcx = t20;

    // 0x180ac5c1b: mov r11, r10
    r11 = v3104;

    // 0x180ac5c1e: shr r11, 0x20
    r11 = t21;

    // 0x180ac5c22: shr r11, cl
    r11 = t22;

    // 0x180ac5c25: xor r11, r10
    r11 = t23;

    // 0x180ac5c28: imul r11, rdx
    r11 = t24;

    // 0x180ac5c2c: xor r11, rbx
    r11 = t25;

    // 0x180ac5c40: xor rcx, r11
    rcx = t26;

    // 0x180ac5c45: or rcx, rsi
    rcx = t27;

    // 0x180ac5c48: sete dl
    rdx = t28;

    // 0x180ac5c55: mov r10, r8
    r10 = v2948;

    // 0x180ac5c58: xor r10, rsi
    r10 = t29;

    // 0x180ac5c5b: imul r10, rsi
    r10 = t30;

    // 0x180ac5c5f: mov rcx, r10
    rcx = v3198;

    // 0x180ac5c62: shr rcx, 0x3c
    rcx = t31;

    // 0x180ac5c66: mov r11, r10
    r11 = v3198;

    // 0x180ac5c69: shr r11, 0x20
    r11 = t32;

    // 0x180ac5c6d: shr r11, cl
    r11 = t33;

    // 0x180ac5c70: xor r11, r10
    r11 = t34;

    // 0x180ac5c73: imul r11, rsi
    r11 = t35;

    // 0x180ac5c77: xor r11, rbx
    r11 = t36;

    // 0x180ac5c8c: sete sil
    rsi = t37;

    // 0x180ac5c90: and esi, edx
    rsi = t38;

    // 0x180ac5ca0: imul rcx, rsi
    rcx = t39;

    // 0x180ac5ca4: add rcx, qword ptr [r12 + 0x50]
    rcx = t40;

    // 0x180ac5cb0: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180ac5cb8: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180ac5cc1: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180ac5cdf: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180ac5cee: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180ac5cfa: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180ac5d1e: imul r10, rdi
    r10 = t41;

    // 0x180ac5d22: mov r14d, r10d
    r14 = t42;

    // 0x180ac5d25: and r14d, 0x3ffffffc
    r14 = t43;

    // 0x180ac5d2c: lea esi, [r10 + r13]
    rsi = t44;

    // 0x180ac5d35: and esi, edx
    rsi = t45;

    // 0x180ac5d37: mov r11, r13
    r11 = v3396;

    // 0x180ac5d3e: mov rbx, r10
    rbx = v3400;

    // 0x180ac5d41: shr rbx, 0x1e
    rbx = t46;

    // 0x180ac5d45: mov edi, ebx
    rdi = t47;

    // 0x180ac5d47: and edi, edx
    rdi = t48;

    // 0x180ac5d4e: seta al
    rax = t49;

    // 0x180ac5d51: add r11d, eax
    r11 = t50;

    // 0x180ac5d54: lea r15d, [r11 + rbx]
    r15 = t51;

    // 0x180ac5d58: mov ecx, r15d
    rcx = t51;

    // 0x180ac5d5b: shl r15, 0x1e
    r15 = t52;

    // 0x180ac5d5f: or rsi, r15
    rsi = t53;

    // 0x180ac5d62: and ecx, edx
    rcx = t54;

    // 0x180ac5d6b: mov r12, r13
    r12 = v3396;

    // 0x180ac5d72: mov r15, r10
    r15 = v3400;

    // 0x180ac5d75: shr r15, 0x3c
    r15 = t55;

    // 0x180ac5d79: add r12b, r15b
    r12 = t56;

    // 0x180ac5d7e: seta cl
    rcx = t57;

    // 0x180ac5d88: sete r11b
    r11 = t58;

    // 0x180ac5d8c: and al, r11b
    rax = t59;

    // 0x180ac5d8f: or al, cl
    rax = t60;

    // 0x180ac5d91: add al, r12b
    rax = t61;

    // 0x180ac5d94: movzx eax, al
    rax = t62;

    // 0x180ac5d97: shl rax, 0x3c
    rax = t63;

    // 0x180ac5da5: and rsi, rcx
    rsi = t64;

    // 0x180ac5da8: or rsi, rax
    rsi = t65;

    // 0x180ac5db2: mov rax, r11
    rax = v3615;

    // 0x180ac5db5: sub rax, rsi
    rax = t66;

    // 0x180ac5db8: mov r12, qword ptr [rbp - 0x28]
    r12 = v2876;

    // 0x180ac5dbc: imul rax, r12
    rax = v3619;

    // 0x180ac5dd1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2807;

    // 0x180ac5de8: imul rcx, r12
    rcx = v3667;

    // 0x180ac5e01: add r10d, r9d
    r10 = t67;

    // 0x180ac5e04: and r10d, edx
    r10 = t68;

    // 0x180ac5e07: mov rcx, r9
    rcx = v3697;

    // 0x180ac5e13: seta al
    rax = t69;

    // 0x180ac5e16: add ecx, eax
    rcx = t70;

    // 0x180ac5e18: add ebx, ecx
    rbx = t71;

    // 0x180ac5e1a: and edx, ebx
    rdx = t72;

    // 0x180ac5e1c: shl rbx, 0x1e
    rbx = t73;

    // 0x180ac5e20: or r10, rbx
    r10 = t74;

    // 0x180ac5e27: add r9b, r15b
    r9 = t56;

    // 0x180ac5e2c: seta dl
    rdx = t75;

    // 0x180ac5e35: sete cl
    rcx = t76;

    // 0x180ac5e38: and al, cl
    rax = t77;

    // 0x180ac5e3a: or al, dl
    rax = t78;

    // 0x180ac5e3c: add al, r9b
    rax = t79;

    // 0x180ac5e49: and r10, rcx
    r10 = t80;

    // 0x180ac5e4c: movzx eax, al
    rax = t81;

    // 0x180ac5e4f: shl rax, 0x3c
    rax = t82;

    // 0x180ac5e53: or r10, rax
    r10 = t83;

    // 0x180ac5e56: mov rbx, r11
    rbx = v3615;

    // 0x180ac5e59: sub rbx, r10
    rbx = t84;

    // 0x180ac5e5c: imul rbx, r12
    rbx = v3867;

    // 0x180ac5e72: mov rsi, rcx
    rsi = v3896;

    // 0x180ac5e75: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3381;

    // 0x180ac5e81: mov rcx, rdx
    rcx = v3900;

    // 0x180ac5e84: mov r9, rdx
    r9 = v3900;

    // 0x180ac5e95: mov rdi, rcx
    rdi = v3939;

    // 0x180ac5e9f: mov rdi, r9
    rdi = v3913;

    // 0x180ac5ed4: mov rdi, r9
    rdi = v3913;

    // 0x180ac5ed7: mov r14, r9
    r14 = v3913;

    // 0x180ac5ee1: mov rcx, rdi
    rcx = v4032;

    // 0x180ac5ee8: mov r9, rdi
    r9 = v4032;

    // 0x180ac5f06: mov rdi, r14
    rdi = v4023;

    // 0x180ac5f10: mov rcx, rdi
    rcx = v4090;

    // 0x180ac5f17: mov r11, rdi
    r11 = v4090;

    // 0x180ac5f42: mov r11, r14
    r11 = v4023;

    // 0x180ac5f45: mov r15, r14
    r15 = v4023;

    // 0x180ac5f4f: mov rcx, r11
    rcx = v4159;

    // 0x180ac5f56: mov r14, r11
    r14 = v4159;

    // 0x180ac5f8d: mov r11, r15
    r11 = v4150;

    // 0x180ac5f97: mov rcx, r11
    rcx = v4253;

    // 0x180ac5f9e: mov r14, r11
    r14 = v4253;

    // 0x180ac5fd2: mov rcx, r9
    rcx = v4337;

    // 0x180ac5fdc: add rcx, rdx
    rcx = v4061;

    // 0x180ac5fdf: imul r12d, dword ptr [rbp - 0xa8], 0x8bde42ff
    r12 = t85;

    // 0x180ac5fea: mov rax, qword ptr [rbp - 0x80]
    rax = v3633;

    // 0x180ac5ff4: lea edx, [rax + r12]
    rdx = t85;

    // 0x180ac5ff8: mov r14, rax
    r14 = v4366;

    // 0x180ac5ffb: mov eax, edx
    rax = t85;

    // 0x180ac5ffd: sub edx, r11d
    rdx = t85;

    // 0x180ac6000: sub edx, r11d
    rdx = t85;

    // 0x180ac6008: mov r15d, r12d
    r15 = t85;

    // 0x180ac6012: and r15d, edi
    r15 = t86;

    // 0x180ac6015: and eax, edi
    rax = t87;

    // 0x180ac6017: and edx, edi
    rdx = t88;

    // 0x180ac6019: sub rcx, r10
    rcx = t89;

    // 0x180ac601c: sub rcx, rbx
    rcx = t90;

    // 0x180ac602b: mov edi, r12d
    rdi = t85;

    // 0x180ac602e: shr edi, 0x14
    rdi = t91;

    // 0x180ac603f: adc di, r14w
    rdi = t92;

    // 0x180ac6043: lea rax, [rbx + r10]
    rax = t93;

    // 0x180ac6047: sub edi, r11d
    rdi = t94;

    // 0x180ac604a: shl edi, 0x14
    rdi = t95;

    // 0x180ac604d: or edi, edx
    rdi = t96;

    // 0x180ac604f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3368;

    // 0x180ac6053: sub edx, edi
    rdx = t97;

    // 0x180ac6058: add edx, edi
    rdx = t96;

    // 0x180ac6067: mov rax, qword ptr [rbp - 8]
    rax = v2891;

    // 0x180ac606e: mov rdi, rcx
    rdi = v4586;

    // 0x180ac607e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2807;

    // 0x180ac60c6: mov r15, qword ptr [rbp - 0x50]
    r15 = v3260;

    // 0x180ac60ca: imul rsi, r15
    rsi = t98;

    // 0x180ac60d8: mov r10, rdx
    r10 = v4696;

    // 0x180ac60db: sub r10, rsi
    r10 = t99;

    // 0x180ac60de: add rsi, r9
    rsi = t100;

    // 0x180ac60e1: imul rax, r15
    rax = t101;

    // 0x180ac60e5: add r9, rax
    r9 = t102;

    // 0x180ac60f6: xor r8, rdi
    r8 = t103;

    // 0x180ac60f9: imul r8, rdi
    r8 = t104;

    // 0x180ac60fd: mov rcx, r8
    rcx = v4754;

    // 0x180ac6100: shr rcx, 0x3c
    rcx = t105;

    // 0x180ac6104: mov r14, r8
    r14 = v4754;

    // 0x180ac6107: shr r14, 0x20
    r14 = t106;

    // 0x180ac610b: shr r14, cl
    r14 = t107;

    // 0x180ac610e: sub rdx, rax
    rdx = t108;

    // 0x180ac6111: xor r14, r8
    r14 = t109;

    // 0x180ac6114: imul r14, rdi
    r14 = t110;

    // 0x180ac6118: xor r14, qword ptr [rbp - 0x88]
    r14 = t111;

    // 0x180ac612d: mov r11, r13
    r11 = v3396;

    // 0x180ac6130: xor r11, r8
    r11 = v4820;

    // 0x180ac6137: mov rcx, r11
    rcx = v4831;

    // 0x180ac613e: mov rax, r11
    rax = v4831;

    // 0x180ac6152: mov r12, r13
    r12 = v3396;

    // 0x180ac6155: xor r12, rbx
    r12 = v4860;

    // 0x180ac615c: mov rcx, r12
    rcx = v4871;

    // 0x180ac6163: mov rdi, r12
    rdi = v4871;

    // 0x180ac6195: mov r8, r13
    r8 = v3396;

    // 0x180ac6198: xor r8, rax
    r8 = v4938;

    // 0x180ac619f: mov rcx, r8
    rcx = v4949;

    // 0x180ac61a6: mov rbx, r8
    rbx = v4949;

    // 0x180ac61c7: mov r9, qword ptr [rbp - 0x28]
    r9 = v2876;

    // 0x180ac61cb: imul r10, r9
    r10 = v4706;

    // 0x180ac61cf: imul rdx, r9
    rdx = v4783;

    // 0x180ac61e1: add r8, r14
    r8 = t112;

    // 0x180ac61e4: imul r8, r15
    r8 = t113;

    // 0x180ac61fa: mov rbx, r13
    rbx = v3396;

    // 0x180ac61fd: xor rbx, r11
    rbx = v5056;

    // 0x180ac6204: mov rcx, rbx
    rcx = v5067;

    // 0x180ac620b: mov r12, rbx
    r12 = v5067;

    // 0x180ac6215: mov r15, qword ptr [rbp - 0x18]
    r15 = v4642;

    // 0x180ac623e: mov rdx, rcx
    rdx = v5141;

    // 0x180ac624f: xor r13, rax
    r13 = v5161;

    // 0x180ac6256: mov rcx, r13
    rcx = v5170;

    // 0x180ac625d: mov rsi, r13
    rsi = v5170;

    // 0x180ac6278: mov rax, rsi
    rax = v5210;

    // 0x180ac627b: sub rax, r8
    rax = t114;

    // 0x180ac6288: add rdi, rax
    rdi = t115;

    // 0x180ac628f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3368;

    // 0x180ac6293: mov rsi, rdx
    rsi = v5252;

    // 0x180ac62a0: xor rsi, r10
    rsi = v5256;

    // 0x180ac62a7: mov rcx, rsi
    rcx = v5265;

    // 0x180ac62ae: mov rax, rsi
    rax = v5265;

    // 0x180ac62b8: add rdi, r8
    rdi = v5036;

    // 0x180ac62c2: mov rsi, rdx
    rsi = v5252;

    // 0x180ac62c5: mov r14, rdx
    r14 = v5252;

    // 0x180ac62d2: xor rsi, r8
    rsi = v5317;

    // 0x180ac62d9: mov rcx, rsi
    rcx = v5326;

    // 0x180ac62e0: mov r10, rsi
    r10 = v5326;

    // 0x180ac6301: mov r8, rdx
    r8 = v5252;

    // 0x180ac630e: xor r8, r10
    r8 = v5384;

    // 0x180ac6315: mov rcx, r8
    rcx = v5393;

    // 0x180ac631c: mov r11, r8
    r11 = v5393;

    // 0x180ac633d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2807;

    // 0x180ac6358: sub r10, rdi
    r10 = t116;

    // 0x180ac635b: imul r10, r8
    r10 = v5473;

    // 0x180ac635f: mov r11, r10
    r11 = v5481;

    // 0x180ac6368: mov rsi, r14
    rsi = v5315;

    // 0x180ac6375: xor rsi, r8
    rsi = v5498;

    // 0x180ac637c: mov rcx, rsi
    rcx = v5507;

    // 0x180ac6383: mov r10, rsi
    r10 = v5507;

    // 0x180ac638d: mov rcx, qword ptr [rbp - 8]
    rcx = v4726;

    // 0x180ac6391: mov r12, qword ptr [rbp - 0x20]
    r12 = v5011;

    // 0x180ac63c2: mov r9, rsi
    r9 = v5592;

    // 0x180ac63c9: mov rsi, r14
    rsi = v5315;

    // 0x180ac63d6: xor rsi, r8
    rsi = v5614;

    // 0x180ac63dd: mov rcx, rsi
    rcx = v5623;

    // 0x180ac63e4: mov r10, rsi
    r10 = v5623;

    // 0x180ac63f8: sub r10, rdi
    r10 = t117;

    // 0x180ac63ff: sub r10, r11
    r10 = t118;

    // 0x180ac640c: add rcx, r10
    rcx = t119;

    // 0x180ac6413: mov rax, qword ptr [rbp - 0x30]
    rax = v3303;

    // 0x180ac6417: add rax, rdi
    rax = t120;

    // 0x180ac641a: lea rsi, [r11 + rcx]
    rsi = v5485;

    // 0x180ac641e: mov r13, rcx
    r13 = v5707;

    // 0x180ac6425: add rax, rsi
    rax = t121;

    // 0x180ac6428: mov r8, rax
    r8 = v5736;

    // 0x180ac642b: add rsi, rdi
    rsi = t122;

    // 0x180ac6438: mov r12, qword ptr [rbp - 0x48]
    r12 = v3316;

    // 0x180ac643c: mov r11, r12
    r11 = v5756;

    // 0x180ac643f: xor r11, r10
    r11 = t123;

    // 0x180ac6442: imul r11, r10
    r11 = t124;

    // 0x180ac6446: mov rcx, r11
    rcx = v5767;

    // 0x180ac6449: shr rcx, 0x3c
    rcx = t125;

    // 0x180ac644d: mov rax, r11
    rax = v5767;

    // 0x180ac6450: shr rax, 0x20
    rax = t126;

    // 0x180ac6454: shr rax, cl
    rax = t127;

    // 0x180ac6461: sub r15, rsi
    r15 = t128;

    // 0x180ac6464: xor rax, r11
    rax = t129;

    // 0x180ac6467: imul rax, r10
    rax = t130;

    // 0x180ac6475: mov r10, r12
    r10 = v5756;

    // 0x180ac6478: xor r10, rsi
    r10 = t131;

    // 0x180ac647b: imul r10, rsi
    r10 = t132;

    // 0x180ac647f: mov rcx, r10
    rcx = v5828;

    // 0x180ac6482: shr rcx, 0x3c
    rcx = t133;

    // 0x180ac6486: mov r11, r10
    r11 = v5828;

    // 0x180ac6489: shr r11, 0x20
    r11 = t134;

    // 0x180ac648d: shr r11, cl
    r11 = t135;

    // 0x180ac6490: xor r11, r10
    r11 = t136;

    // 0x180ac6493: imul r11, rsi
    r11 = t137;

    // 0x180ac6497: xor r11, rax
    r11 = t138;

    // 0x180ac64a4: xor rsi, r11
    rsi = t139;

    // 0x180ac64b1: mov rbx, r12
    rbx = v5756;

    // 0x180ac64b4: xor rbx, r11
    rbx = t140;

    // 0x180ac64b7: imul rbx, r11
    rbx = t141;

    // 0x180ac64bb: mov rcx, rbx
    rcx = v5895;

    // 0x180ac64be: shr rcx, 0x3c
    rcx = t142;

    // 0x180ac64c2: mov r10, rbx
    r10 = v5895;

    // 0x180ac64c5: shr r10, 0x20
    r10 = t143;

    // 0x180ac64c9: shr r10, cl
    r10 = t144;

    // 0x180ac64cc: xor r10, rbx
    r10 = t145;

    // 0x180ac64cf: imul r10, r11
    r10 = t146;

    // 0x180ac64d3: xor r10, rax
    r10 = t147;

    // 0x180ac64e0: mov rbx, r12
    rbx = v5756;

    // 0x180ac64e3: xor rbx, r11
    rbx = t148;

    // 0x180ac64e6: imul rbx, r11
    rbx = t149;

    // 0x180ac64ea: mov rcx, rbx
    rcx = v5953;

    // 0x180ac64ed: shr rcx, 0x3c
    rcx = t150;

    // 0x180ac64f1: mov r14, rbx
    r14 = v5953;

    // 0x180ac64f4: shr r14, 0x20
    r14 = t151;

    // 0x180ac64f8: shr r14, cl
    r14 = t152;

    // 0x180ac6505: xor rcx, r10
    rcx = t153;

    // 0x180ac6508: or rcx, rsi
    rcx = t154;

    // 0x180ac650b: xor r14, rbx
    r14 = t155;

    // 0x180ac650e: imul r14, r11
    r14 = t156;

    // 0x180ac6512: xor r14, rax
    r14 = t157;

    // 0x180ac651f: xor rsi, r14
    rsi = t158;

    // 0x180ac6522: mov r9, qword ptr [rbp - 0x68]
    r9 = v3898;

    // 0x180ac6536: add r8, r15
    r8 = v5744;

    // 0x180ac653f: or rsi, rcx
    rsi = t159;

    // 0x180ac6542: sete dl
    rdx = t160;

    // 0x180ac654f: mov r10, r12
    r10 = v5756;

    // 0x180ac6552: xor r10, rsi
    r10 = t161;

    // 0x180ac6555: imul r10, rsi
    r10 = t162;

    // 0x180ac6559: mov rcx, r10
    rcx = v6099;

    // 0x180ac655c: shr rcx, 0x3c
    rcx = t163;

    // 0x180ac6560: mov r11, r10
    r11 = v6099;

    // 0x180ac6563: shr r11, 0x20
    r11 = t164;

    // 0x180ac6567: shr r11, cl
    r11 = t165;

    // 0x180ac656a: xor r11, r10
    r11 = t166;

    // 0x180ac656d: imul r11, rsi
    r11 = t167;

    // 0x180ac6571: xor r11, rax
    r11 = t168;

    // 0x180ac6574: sub r11, rdi
    r11 = t169;

    // 0x180ac6577: mov r12, qword ptr [rbp - 0x60]
    r12 = v5485;

    // 0x180ac657b: sub r11, r12
    r11 = t170;

    // 0x180ac657e: sub r11, r13
    r11 = v6156;

    // 0x180ac6581: sub r11, r15
    r11 = v6164;

    // 0x180ac658e: add r8, r11
    r8 = t171;

    // 0x180ac659b: mov r10, qword ptr [rbp - 0x58]
    r10 = v3381;

    // 0x180ac65a6: mov rcx, r10
    rcx = v6201;

    // 0x180ac65ad: mov rax, r10
    rax = v6201;

    // 0x180ac65ba: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4319;

    // 0x180ac65d6: mov r13, qword ptr [rbp - 0x30]
    r13 = v3303;

    // 0x180ac65dd: add rsi, qword ptr [rbp - 0x78]
    rsi = t172;

    // 0x180ac65e1: mov r10, qword ptr [rbp - 0x50]
    r10 = v3260;

    // 0x180ac65e5: imul rsi, r10
    rsi = t173;

    // 0x180ac65fe: sub r13, rsi
    r13 = t174;

    // 0x180ac660b: add rbx, r13
    rbx = t175;

    // 0x180ac6612: add r13, rax
    r13 = t176;

    // 0x180ac6615: sub rax, rdi
    rax = t177;

    // 0x180ac6618: sub rax, r12
    rax = t178;

    // 0x180ac661b: sub rax, qword ptr [rbp - 0x18]
    rax = v6367;

    // 0x180ac661f: sub rax, r15
    rax = v6375;

    // 0x180ac6622: mov r12, rdx
    r12 = v6230;

    // 0x180ac6629: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6053;

    // 0x180ac662d: add rdi, r8
    rdi = v6397;

    // 0x180ac6630: sub rax, r8
    rax = v6383;

    // 0x180ac663d: add r8, rax
    r8 = t179;

    // 0x180ac6648: add r8, rdi
    r8 = v6399;

    // 0x180ac664f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2807;

    // 0x180ac665d: or rcx, qword ptr [rbp - 0x90]
    rcx = v2846;

    // 0x180ac667b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3355;

    // 0x180ac6682: sub r11, rsi
    r11 = t180;

    // 0x180ac6685: mov r9, qword ptr [rbp - 0x28]
    r9 = v6036;

    // 0x180ac668d: add r11, rsi
    r11 = v6492;

    // 0x180ac6690: sub rax, r11
    rax = t181;

    // 0x180ac669d: add rdi, rax
    rdi = t182;

    // 0x180ac66aa: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3316;

    // 0x180ac66ae: sub rsi, rax
    rsi = v6547;

    // 0x180ac66c3: imul r8, r10
    r8 = t183;

    // 0x180ac66d1: add r10, r8
    r10 = t184;

    // 0x180ac66d4: mov r15, qword ptr [rbp - 0x80]
    r15 = v5141;

    // 0x180ac66dc: sub r8, r10
    r8 = v6574;

    // 0x180ac66e9: add rax, r8
    rax = t185;

    // 0x180ac66ec: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5453;

    // 0x180ac66f3: imul rax, r14
    rax = v6604;

    // 0x180ac66fb: sub r8, rax
    r8 = t186;

    // 0x180ac6708: add rax, r8
    rax = t187;

    // 0x180ac670b: mov rdx, qword ptr [rbp - 8]
    rdx = v5592;

    // 0x180ac6717: sub r8, rax
    r8 = v6629;

    // 0x180ac6724: add rax, r8
    rax = t188;

    // 0x180ac6732: sub r8, rax
    r8 = v6664;

    // 0x180ac673f: add rax, r8
    rax = t189;

    // 0x180ac674a: or r12, r9
    r12 = v6502;

    // 0x180ac674d: or rcx, rdx
    rcx = v6647;

    // 0x180ac6750: or rcx, r12
    rcx = v6730;

    // 0x180ac6757: or rcx, qword ptr [rbp - 0x40]
    rcx = v6239;

    // 0x180ac675f: add rcx, qword ptr [rbp - 0xb8]
    rcx = v6534;

    // 0x180ac6766: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x180ac676d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6440;

    // 0x180ac6790: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2805;

    // 0x180ac6797: sub rcx, rdi
    rcx = t190;

    // 0x180ac679a: imul rcx, qword ptr [rbp - 0x50]
    rcx = t191;

    // 0x180ac679f: add rdi, rcx
    rdi = t192;

    // 0x180ac67a2: sub rax, rdi
    rax = t193;

    // 0x180ac67af: add rdx, rax
    rdx = t194;

    // 0x180ac67c0: mov rax, rsi
    rax = v6862;

    // 0x180ac67c3: sub rax, rdi
    rax = t195;

    // 0x180ac67c6: mov r9, rdi
    r9 = v6832;

    // 0x180ac67c9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3355;

    // 0x180ac67d0: add rdi, rax
    rdi = t196;

    // 0x180ac67d3: sub rdi, rdx
    rdi = v6878;

    // 0x180ac67d6: imul rdi, r14
    rdi = v6886;

    // 0x180ac67da: add rcx, rdx
    rcx = v6828;

    // 0x180ac67dd: add rcx, rdi
    rcx = t197;

    // 0x180ac67e0: sub rsi, rcx
    rsi = t198;

    // 0x180ac67e3: add rax, qword ptr [rbp - 0x58]
    rax = t199;

    // 0x180ac67e7: sub rax, rdx
    rax = v6922;

    // 0x180ac67ea: add rdx, r9
    rdx = v6874;

    // 0x180ac67ed: sub rax, rdi
    rax = t200;

    // 0x180ac67f0: add rdx, rdi
    rdx = t201;

    // 0x180ac67f3: mov rcx, rsi
    rcx = v6914;

    // 0x180ac67fb: sub rax, rcx
    rax = v6946;

    // 0x180ac67fe: sub rsi, rcx
    rsi = v6914;

    // 0x180ac6801: add rdx, rcx
    rdx = v6954;

    // 0x180ac6808: sub rsi, rax
    rsi = v6976;

    // 0x180ac680b: add rdx, rax
    rdx = v6984;

    // 0x180ac6818: add rax, rdx
    rax = t202;

    // 0x180ac6820: add rax, rsi
    rax = v7014;

    // 0x180ac6823: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2807;

    // 0x180ac682c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4362;

    // 0x180ac6833: mov edx, esi
    rdx = t85;

    // 0x180ac6835: shl edx, cl
    rdx = t203;

    // 0x180ac6837: xor edx, esi
    rdx = t204;

    // 0x180ac683b: mov r9, rdi
    r9 = v7034;

    // 0x180ac6844: mov esi, edx
    rsi = t204;

    // 0x180ac6846: shr esi, cl
    rsi = t205;

    // 0x180ac6848: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2673;

    // 0x180ac6853: xor esi, edx
    rsi = t206;

    // 0x180ac686b: mov edx, esi
    rdx = t206;

    // 0x180ac686d: shl edx, cl
    rdx = t207;

    // 0x180ac686f: xor edx, esi
    rdx = t208;

    // 0x180ac6871: add rbx, qword ptr [rbp - 0x88]
    rbx = t209;

    // 0x180ac687c: or r15, qword ptr [rbp - 0x50]
    r15 = v3260;

    // 0x180ac6880: rol edx, 0x1e
    rdx = t210;

    // 0x180ac688d: imul r9, rdx
    r9 = t211;

    // 0x180ac689b: imul rsi, rdx
    rsi = t212;

    // 0x180ac68ac: add rdx, rsi
    rdx = t213;

    // 0x180ac68af: imul rdx, r15
    rdx = t214;

    // 0x180ac68b3: add r9, rdx
    r9 = t215;

    // 0x180ac68b6: sub rsi, rdx
    rsi = t216;

    // 0x180ac68b9: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3342;

    // 0x180ac68c0: add r12, rsi
    r12 = t217;

    // 0x180ac68c3: imul r12, r14
    r12 = v7235;

    // 0x180ac68c7: mov r14, qword ptr [rbp - 0x18]
    r14 = v6557;

    // 0x180ac68cb: add r14, r11
    r14 = v6508;

    // 0x180ac68d8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3381;

    // 0x180ac68dc: mov rdi, rdx
    rdi = v7259;

    // 0x180ac68e6: mov rcx, rdi
    rcx = v7270;

    // 0x180ac68ed: mov r11, rdi
    r11 = v7270;

    // 0x180ac690b: mov rcx, rdx
    rcx = v7315;

    // 0x180ac6912: mov rax, rdx
    rax = v7315;

    // 0x180ac6945: sub rax, r14
    rax = t218;

    // 0x180ac6952: add rcx, rax
    rcx = t219;

    // 0x180ac6955: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6322;

    // 0x180ac6959: sub rdx, rbx
    rdx = v7399;

    // 0x180ac6966: add rax, rdx
    rax = t220;

    // 0x180ac696e: sub r13, rbx
    r13 = v6351;

    // 0x180ac6971: sub r13, rax
    r13 = v7423;

    // 0x180ac697e: add rdx, r13
    rdx = t221;

    // 0x180ac6981: mov r11, qword ptr [rbp - 0x20]
    r11 = v6715;

    // 0x180ac6985: sub r8, r11
    r8 = v6697;

    // 0x180ac6992: add r8, rdi
    r8 = t222;

    // 0x180ac6995: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6239;

    // 0x180ac69a5: or rdi, qword ptr [rbp - 8]
    rdi = v5592;

    // 0x180ac69a9: or rdi, qword ptr [rbp - 0x60]
    rdi = v6730;

    // 0x180ac69ad: add rsi, qword ptr [rbp - 0xa8]
    rsi = t223;

    // 0x180ac69b4: add r9, r12
    r9 = t224;

    // 0x180ac69b7: sub rsi, r12
    rsi = t225;

    // 0x180ac69be: add rsi, r9
    rsi = v7505;

    // 0x180ac69c1: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x180ac69d0: add rcx, r14
    rcx = v7249;

    // 0x180ac69db: add rbx, qword ptr [rbp - 0x70]
    rbx = v6286;

    // 0x180ac69df: add rbx, rax
    rbx = v7565;

    // 0x180ac69ec: add rax, rbx
    rax = t226;

    // 0x180ac69ef: add rax, rdx
    rax = v7583;

    // 0x180ac69fa: mov rax, qword ptr [rbp - 0x78]
    rax = v6303;

    // 0x180ac6a06: add r10, qword ptr [rbp - 0xe0]
    r10 = v3284;

    // 0x180ac6a0d: add r10, qword ptr [rbp - 0x38]
    r10 = t227;

    // 0x180ac6a11: add r10, qword ptr [rbp - 0x48]
    r10 = v7631;

    // 0x180ac6a15: add r10, qword ptr [rbp - 0x90]
    r10 = v7639;

    // 0x180ac6a1c: add r10, r11
    r10 = v7647;

    // 0x180ac6a1f: add r10, r8
    r10 = v7655;

    // 0x180ac6a2c: add rax, r10
    rax = t228;

    // 0x180ac6a2f: add rax, qword ptr [rbp - 0x30]
    rax = t229;

    // 0x180ac6a3a: pop rbp
    rbp = v2057;

    // 0x180403dc2: mov rsp, r12
    rsp = v7533;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6773;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7026;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7525;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7546;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18000fc45: mov r8, rcx
    r8 = v7729;

    // 0x18000fc52: mov r10, rdx
    r10 = v7731;

    // 0x18000fc55: imul r10, r9
    r10 = t230;

    // 0x18000fc59: mov rax, r10
    rax = v7835;

    // 0x18000fc5c: shr rax, 0x20
    rax = t231;

    // 0x18000fc60: mov rcx, r10
    rcx = v7835;

    // 0x18000fc63: shr rcx, 0x3c
    rcx = t232;

    // 0x18000fc67: shr rax, cl
    rax = t233;

    // 0x18000fc6a: xor rax, r10
    rax = t234;

    // 0x18000fc6d: imul rax, r9
    rax = t235;

    // 0x18000fc71: xor rax, rdx
    rax = t236;

    // 0x18000fc7e: imul rdx, rax
    rdx = t237;

    // 0x18000fc8c: xor rcx, rdx
    rcx = t238;

    // 0x18000fc99: imul rdx, rax
    rdx = t239;

    // 0x18000fca7: xor r10, rdx
    r10 = t240;

    // 0x18000fcb4: imul rdx, rax
    rdx = t241;

    // 0x18000fcc2: xor r11, rdx
    r11 = t242;

    // 0x18000fccf: imul rdx, rax
    rdx = t243;

    // 0x18000fcdd: xor rsi, rdx
    rsi = t244;

    // 0x18000fce0: mov r9, rcx
    r9 = v7890;

    // 0x18000fce8: mov rax, r9
    rax = v7942;

    // 0x18000fceb: mul r8
    rax = t245;
    rdx = t246;

    // 0x18000fcee: div r11
    rax = t247;
    rdx = t248;

    // 0x18000fcf3: mov r9, rdx
    r9 = v7960;

    // 0x18000fcfa: mov rax, r8
    rax = v7829;

    // 0x18000fcfd: mul r8
    rax = t249;
    rdx = t250;

    // 0x18000fd04: add rdx, rdi
    rdx = v7975;

    // 0x18000fd07: mov rbx, r10
    rbx = v7905;

    // 0x18000fd0a: shr rbx, cl
    rbx = t251;

    // 0x18000fd0d: add rdx, rdi
    rdx = v7983;

    // 0x18000fd10: div r11
    rax = t252;
    rdx = t253;

    // 0x18000fd13: mov r8, rdx
    r8 = v8009;

    // 0x18000fd19: mov r10, rbx
    r10 = v7993;

    // 0x18000fd1e: mov rax, r9
    rax = v7969;

    // 0x18000fd21: pop rbx
    rbx = v7749;

    // 0x18000fd22: pop rdi
    rdi = v7715;

    // 0x18000fd23: pop rsi
    rsi = v7757;

    // 0x18039013d: pop rax
    rax = t254;

    // 0x180390143: pop rax
    rax = v8024;

    // 0x18039025e: pop rbx
    rbx = v8026;

    // 0x18039025f: pop rax
    rax = v8101;

    // 0x1803901b4: pop rax
    rax = v8228;

    // 0x1809f0f4e: mov rax, qword ptr [r12]
    rax = v8655;

    // 0x1810398d2: mov rbp, rsp
    rbp = v8748;

    // 0x1810398dc: mov rax, qword ptr [r12]
    rax = v8688;

    // 0x1810398e7: mov rax, qword ptr [r12 + 8]
    rax = v8029;

    // 0x1810398f3: mov rax, qword ptr [r12 + 0xc0]
    rax = v8376;

    // 0x1810398fb: mov r13, qword ptr [r12 + 0x198]
    r13 = v8709;

    // 0x18103993e: mov rdx, r9
    rdx = v8844;

    // 0x181039951: mov rdx, rsi
    rdx = v8840;

    // 0x181039958: imul rdi, rsi
    rdi = v8864;

    // 0x181039975: mov rdx, rsi
    rdx = v8907;

    // 0x181039978: imul rdx, rdi
    rdx = v8925;

    // 0x181039988: mov rdx, qword ptr [r12 + 0x38]
    rdx = v8011;

    // 0x181039991: mov rdx, qword ptr [r12 + 0x78]
    rdx = v7890;

    // 0x18103999a: mov rdx, qword ptr [r12 + 0x80]
    rdx = v8009;

    // 0x1810399a9: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v7741;

    // 0x1810399b8: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v7969;

    // 0x1810399c4: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v7751;

    // 0x1810399d3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v8032;

    // 0x1810399e2: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8389;

    // 0x1810399f1: mov rdx, qword ptr [r12 + 0x178]
    rdx = v7771;

    // 0x181039a00: mov rdx, qword ptr [r12 + 0x190]
    rdx = v8021;

    // 0x181039a27: mov r10, rdx
    r10 = v9084;

    // 0x181039a2a: xor r10, r8
    r10 = v9086;

    // 0x181039a31: mov rcx, r10
    rcx = v9097;

    // 0x181039a38: mov rdi, r10
    rdi = v9097;

    // 0x181039a53: mov r11, rdx
    r11 = v9084;

    // 0x181039a56: xor r11, r10
    r11 = v9137;

    // 0x181039a5d: mov rcx, r11
    rcx = v9148;

    // 0x181039a64: mov r8, r11
    r8 = v9148;

    // 0x181039a82: mov r11, rdx
    r11 = v9084;

    // 0x181039a85: xor r11, r10
    r11 = v9195;

    // 0x181039a8c: mov rcx, r11
    rcx = v9206;

    // 0x181039a93: mov rbx, r11
    rbx = v9206;

    // 0x181039ace: mov r11, rdx
    r11 = v9084;

    // 0x181039ad1: xor r11, r10
    r11 = v9278;

    // 0x181039ad8: mov rcx, r11
    rcx = v9289;

    // 0x181039adf: mov rbx, r11
    rbx = v9289;

    // 0x181039b2d: mov r8, rdx
    r8 = v9084;

    // 0x181039b34: mov r11, rdx
    r11 = v9084;

    // 0x181039bd4: imul rdi, rdx
    rdi = v9374;

    // 0x181039be4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8840;

    // 0x181039be8: imul rcx, rdx
    rcx = v9655;

    // 0x181039bfc: mov rcx, r9
    rcx = v8844;

    // 0x181039c0f: imul rdi, rdx
    rdi = v9714;

    // 0x181039c19: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9043;

    // 0x181039c20: lea rcx, [rdx + 0x27]
    rcx = t255;

    // 0x181039c2e: mov r10, rcx
    r10 = v9744;

    // 0x181039c31: and r10, r8
    r10 = t256;

    // 0x181039c3e: or rcx, rbx
    rcx = t257;

    // 0x181039c41: mov rdi, rdx
    rdi = v9742;

    // 0x181039c44: sub rdi, rcx
    rdi = t258;

    // 0x181039c47: dec rdi
    rdi = t259;

    // 0x181039c4a: and rdi, r8
    rdi = t260;

    // 0x181039c4d: mov r14, rdx
    r14 = v9742;

    // 0x181039c50: shr r14, 0x2a
    r14 = t261;

    // 0x181039c5b: setb r12b
    r12 = t262;

    // 0x181039c5f: lea r10, [rdx + 7]
    r10 = t263;

    // 0x181039c63: and r10, r8
    r10 = t264;

    // 0x181039c69: adc r12d, r14d
    r12 = t265;

    // 0x181039c6c: neg rcx
    rcx = t266;

    // 0x181039c6f: add rcx, rdx
    rcx = t267;

    // 0x181039c72: add rcx, 7
    rcx = t268;

    // 0x181039c76: mov rbx, rdx
    rbx = v9742;

    // 0x181039c79: and rcx, r8
    rcx = t269;

    // 0x181039c7f: sbb r12d, 0
    r12 = t270;

    // 0x181039c86: mov edx, r12d
    rdx = t270;

    // 0x181039c89: adc edx, -1
    rdx = t271;

    // 0x181039c8c: shl rdx, 0x2a
    rdx = t272;

    // 0x181039c90: or rdx, rdi
    rdx = t273;

    // 0x181039c93: mov r11, rdx
    r11 = v9918;

    // 0x181039cac: mov r14, rdx
    r14 = v9955;

    // 0x181039ce8: mov rdi, r9
    rdi = v8844;

    // 0x181039d04: imul r8, rdi
    r8 = v10033;

    // 0x181039d12: shl r12, 0x2a
    r12 = t274;

    // 0x181039d16: or r12, rcx
    r12 = t275;

    // 0x181039d2a: mov rcx, r9
    rcx = v8844;

    // 0x181039d3d: imul r8, rdi
    r8 = v10129;

    // 0x181039d97: sub rcx, r11
    rcx = t276;

    // 0x181039d9a: imul rcx, rdi
    rcx = v10238;

    // 0x181039da2: imul r8, rdi
    r8 = v10228;

    // 0x181039db0: mov r14, rbx
    r14 = v9866;

    // 0x181039db3: xor r14, r9
    r14 = t277;

    // 0x181039db6: imul r14, r9
    r14 = t278;

    // 0x181039dba: mov rcx, r14
    rcx = v10276;

    // 0x181039dbd: shr rcx, 0x3c
    rcx = t279;

    // 0x181039dc1: mov rdi, r14
    rdi = v10276;

    // 0x181039dc4: shr rdi, 0x20
    rdi = t280;

    // 0x181039dc8: shr rdi, cl
    rdi = t281;

    // 0x181039dd8: xor rdi, r14
    rdi = t282;

    // 0x181039ddb: imul rdi, r9
    rdi = t283;

    // 0x181039de9: mov r9, rbx
    r9 = v9866;

    // 0x181039dec: xor r9, r8
    r9 = t284;

    // 0x181039def: imul r9, r8
    r9 = t285;

    // 0x181039df3: mov rcx, r9
    rcx = v10354;

    // 0x181039df6: shr rcx, 0x3c
    rcx = t286;

    // 0x181039dfa: mov rdx, r9
    rdx = v10354;

    // 0x181039dfd: shr rdx, 0x20
    rdx = t287;

    // 0x181039e01: shr rdx, cl
    rdx = t288;

    // 0x181039e04: xor rdx, r9
    rdx = t289;

    // 0x181039e07: imul rdx, r8
    rdx = t290;

    // 0x181039e1d: mov r10, qword ptr [rbp - 0x68]
    r10 = v8907;

    // 0x181039e21: imul r12, r10
    r12 = v10398;

    // 0x181039e25: xor rdi, rdx
    rdi = t291;

    // 0x181039e3f: mov r13, rbx
    r13 = v9866;

    // 0x181039e42: xor r13, r9
    r13 = t292;

    // 0x181039e45: imul r13, r9
    r13 = t293;

    // 0x181039e49: mov rcx, r13
    rcx = v10440;

    // 0x181039e4c: shr rcx, 0x3c
    rcx = t294;

    // 0x181039e50: mov r8, r13
    r8 = v10440;

    // 0x181039e53: shr r8, 0x20
    r8 = t295;

    // 0x181039e57: shr r8, cl
    r8 = t296;

    // 0x181039e5a: add r11, rdi
    r11 = t297;

    // 0x181039e5d: xor r8, r13
    r8 = t298;

    // 0x181039e60: imul r8, r9
    r8 = t299;

    // 0x181039e64: xor r8, rdx
    r8 = t300;

    // 0x181039e71: mov r9, rbx
    r9 = v9866;

    // 0x181039e74: xor r9, rdi
    r9 = t301;

    // 0x181039e77: imul r9, rdi
    r9 = t302;

    // 0x181039e7b: mov rcx, r9
    rcx = v10506;

    // 0x181039e7e: shr rcx, 0x3c
    rcx = t303;

    // 0x181039e82: mov r13, r9
    r13 = v10506;

    // 0x181039e85: shr r13, 0x20
    r13 = t304;

    // 0x181039e89: shr r13, cl
    r13 = t305;

    // 0x181039e96: xor rcx, r8
    rcx = t306;

    // 0x181039e99: xor r13, r9
    r13 = t307;

    // 0x181039e9c: imul r13, rdi
    r13 = t308;

    // 0x181039ea0: xor r13, rdx
    r13 = t309;

    // 0x181039ead: xor rdi, r13
    rdi = t310;

    // 0x181039eba: imul r10, rax
    r10 = v10571;

    // 0x181039ebe: or rdi, rcx
    rdi = t311;

    // 0x181039ec1: sete dil
    rdi = t312;

    // 0x181039ecf: mov rax, rbx
    rax = v9866;

    // 0x181039ed2: xor rax, r9
    rax = t313;

    // 0x181039ed5: imul rax, r9
    rax = t314;

    // 0x181039ed9: mov rcx, rax
    rcx = v10597;

    // 0x181039edc: shr rcx, 0x3c
    rcx = t315;

    // 0x181039ee0: mov r13, rax
    r13 = v10597;

    // 0x181039ee3: shr r13, 0x20
    r13 = t316;

    // 0x181039ee7: shr r13, cl
    r13 = t317;

    // 0x181039eea: xor r13, rax
    r13 = t318;

    // 0x181039eed: imul r13, r9
    r13 = t319;

    // 0x181039ef1: xor r13, rdx
    r13 = t320;

    // 0x181039ef4: mov r8, qword ptr [rbp - 0x10]
    r8 = v8840;

    // 0x181039ef8: and r8b, dil
    r8 = t321;

    // 0x181039f34: sete cl
    rcx = t322;

    // 0x181039f37: mov rdi, rcx
    rdi = v10700;

    // 0x181039f44: mov rsi, rbx
    rsi = v9866;

    // 0x181039f47: xor rsi, rdx
    rsi = t323;

    // 0x181039f4a: imul rsi, rdx
    rsi = t324;

    // 0x181039f4e: mov rcx, rsi
    rcx = v10715;

    // 0x181039f51: shr rcx, 0x3c
    rcx = t325;

    // 0x181039f55: mov rax, rsi
    rax = v10715;

    // 0x181039f58: shr rax, 0x20
    rax = t326;

    // 0x181039f5c: shr rax, cl
    rax = t327;

    // 0x181039f5f: movzx ecx, r8b
    rcx = t328;

    // 0x181039f63: and edi, ecx
    rdi = t329;

    // 0x181039f65: mov r8, rdi
    r8 = v10749;

    // 0x181039f6f: xor rax, rsi
    rax = t330;

    // 0x181039f72: imul rax, rdx
    rax = t331;

    // 0x181039f80: mov rdi, rbx
    rdi = v9866;

    // 0x181039f83: xor rdi, rsi
    rdi = t332;

    // 0x181039f86: imul rdi, rsi
    rdi = t333;

    // 0x181039f8a: mov rcx, rdi
    rcx = v10791;

    // 0x181039f8d: shr rcx, 0x3c
    rcx = t334;

    // 0x181039f91: mov rdx, rdi
    rdx = v10791;

    // 0x181039f94: shr rdx, 0x20
    rdx = t335;

    // 0x181039f98: shr rdx, cl
    rdx = t336;

    // 0x181039f9b: xor rdx, rdi
    rdx = t337;

    // 0x181039f9e: imul rdx, rsi
    rdx = t338;

    // 0x181039fa2: xor rdx, rax
    rdx = t339;

    // 0x181039faf: mov rdi, rbx
    rdi = v9866;

    // 0x181039fb2: xor rdi, rsi
    rdi = t340;

    // 0x181039fb5: imul rdi, rsi
    rdi = t341;

    // 0x181039fb9: mov rcx, rdi
    rcx = v10849;

    // 0x181039fbc: shr rcx, 0x3c
    rcx = t342;

    // 0x181039fc0: mov r15, rdi
    r15 = v10849;

    // 0x181039fc3: shr r15, 0x20
    r15 = t343;

    // 0x181039fc7: shr r15, cl
    r15 = t344;

    // 0x181039fd4: xor rcx, rdx
    rcx = t345;

    // 0x181039fd7: xor r15, rdi
    r15 = t346;

    // 0x181039fda: imul r15, rsi
    r15 = t347;

    // 0x181039fde: xor r15, rax
    r15 = t348;

    // 0x181039feb: xor rsi, r15
    rsi = t349;

    // 0x181039fee: imul r11, r8
    r11 = t350;

    // 0x181039ff6: mov r14, qword ptr [rbp - 0x60]
    r14 = v8798;

    // 0x18103a009: sub r12, r11
    r12 = t351;

    // 0x18103a016: add r9, r12
    r9 = t352;

    // 0x18103a01d: or rsi, rcx
    rsi = t353;

    // 0x18103a027: sete dl
    rdx = t354;

    // 0x18103a034: mov r15, rbx
    r15 = v9866;

    // 0x18103a037: xor r15, rsi
    r15 = t355;

    // 0x18103a03a: imul r15, rsi
    r15 = t356;

    // 0x18103a03e: mov rcx, r15
    rcx = v11008;

    // 0x18103a041: shr rcx, 0x3c
    rcx = t357;

    // 0x18103a045: mov r13, r15
    r13 = v11008;

    // 0x18103a048: shr r13, 0x20
    r13 = t358;

    // 0x18103a04c: shr r13, cl
    r13 = t359;

    // 0x18103a04f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9918;

    // 0x18103a053: mov r8, qword ptr [rbp - 0x48]
    r8 = v10246;

    // 0x18103a05b: xor r13, r15
    r13 = t360;

    // 0x18103a05e: imul r13, rsi
    r13 = t361;

    // 0x18103a066: xor r13, rax
    r13 = t362;

    // 0x18103a073: xor rdx, r13
    rdx = t363;

    // 0x18103a082: sete dl
    rdx = t364;

    // 0x18103a08a: mov r8, rdx
    r8 = v11105;

    // 0x18103a09b: xor rbx, rdx
    rbx = t365;

    // 0x18103a09e: imul rbx, rdx
    rbx = t366;

    // 0x18103a0a2: mov rcx, rbx
    rcx = v11134;

    // 0x18103a0a5: shr rcx, 0x3c
    rcx = t367;

    // 0x18103a0a9: mov rdi, rbx
    rdi = v11134;

    // 0x18103a0ac: shr rdi, 0x20
    rdi = t368;

    // 0x18103a0b0: shr rdi, cl
    rdi = t369;

    // 0x18103a0b3: xor rdi, rbx
    rdi = t370;

    // 0x18103a0b6: imul rdi, rdx
    rdi = t371;

    // 0x18103a0ba: xor rdi, rax
    rdi = t372;

    // 0x18103a0c8: lea rax, [r12 + rdi]
    rax = t373;

    // 0x18103a0cc: sub rax, r9
    rax = v11203;

    // 0x18103a0d9: add rdi, rax
    rdi = t374;

    // 0x18103a0e8: sub r12, rcx
    r12 = v10955;

    // 0x18103a0f5: add rbx, r12
    rbx = t375;

    // 0x18103a102: mov r11, qword ptr [rbp - 0xa0]
    r11 = v8783;

    // 0x18103a109: mov r15, r11
    r15 = v11260;

    // 0x18103a10c: xor r15, r8
    r15 = v11258;

    // 0x18103a113: mov rcx, r15
    rcx = v11271;

    // 0x18103a11a: mov rsi, r15
    rsi = v11271;

    // 0x18103a12e: mov rdx, r11
    rdx = v11260;

    // 0x18103a131: xor rdx, r13
    rdx = v11300;

    // 0x18103a138: mov rcx, rdx
    rcx = v11311;

    // 0x18103a13f: mov rax, rdx
    rax = v11311;

    // 0x18103a171: mov rdx, r11
    rdx = v11260;

    // 0x18103a174: xor rdx, rax
    rdx = v11378;

    // 0x18103a17b: mov rcx, rdx
    rcx = v11389;

    // 0x18103a182: mov r8, rdx
    r8 = v11389;

    // 0x18103a1ad: mov r8, r11
    r8 = v11260;

    // 0x18103a1b0: xor r8, rdx
    r8 = v11445;

    // 0x18103a1b7: mov rcx, r8
    rcx = v11456;

    // 0x18103a1be: mov r13, r8
    r13 = v11456;

    // 0x18103a1e2: mov r8, r14
    r8 = v10929;

    // 0x18103a1f1: mov r13, qword ptr [rbp - 0x70]
    r13 = v9955;

    // 0x18103a215: mov r8, r11
    r8 = v11260;

    // 0x18103a218: xor r8, rax
    r8 = v11578;

    // 0x18103a21f: mov rcx, r8
    rcx = v11589;

    // 0x18103a226: mov r15, r8
    r15 = v11589;

    // 0x18103a23a: mov r12, qword ptr [rbp - 0x40]
    r12 = v10064;

    // 0x18103a23e: mov r14, qword ptr [rbp - 0x18]
    r14 = v10090;

    // 0x18103a253: add r15, qword ptr [rbp - 0xc0]
    r15 = t376;

    // 0x18103a25a: sub r15, r9
    r15 = v11660;

    // 0x18103a25d: sub r15, rdi
    r15 = v11668;

    // 0x18103a260: sub r15, rbx
    r15 = v11676;

    // 0x18103a26d: add rax, r15
    rax = t377;

    // 0x18103a277: add r10, qword ptr [rbp - 0x38]
    r10 = t378;

    // 0x18103a27b: add r10, qword ptr [rbp - 0x30]
    r10 = v11710;

    // 0x18103a27f: add r10, rbx
    r10 = v11718;

    // 0x18103a28c: add rcx, r10
    rcx = t379;

    // 0x18103a293: mov r15, r13
    r15 = v11635;

    // 0x18103a29a: add rcx, rax
    rcx = v11736;

    // 0x18103a2a1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8952;

    // 0x18103a2a5: sub rdx, r11
    rdx = v11780;

    // 0x18103a2a8: mov rax, qword ptr [rbp - 0x90]
    rax = v10749;

    // 0x18103a2af: mov rbx, rax
    rbx = v11790;

    // 0x18103a2b2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8907;

    // 0x18103a2b6: or rbx, rsi
    rbx = t380;

    // 0x18103a2b9: imul rdx, rbx
    rdx = t381;

    // 0x18103a2bd: add rdx, r11
    rdx = v11803;

    // 0x18103a2ce: sub rcx, rdx
    rcx = t382;

    // 0x18103a2d1: mov rdi, rdx
    rdi = v11807;

    // 0x18103a2de: add rdx, rcx
    rdx = t383;

    // 0x18103a2e1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11105;

    // 0x18103a2e5: or rcx, qword ptr [rbp - 0x58]
    rcx = v10942;

    // 0x18103a2ed: mov r10, rcx
    r10 = v11846;

    // 0x18103a2f0: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9017;

    // 0x18103a2fa: sub rcx, rdi
    rcx = t384;

    // 0x18103a2fd: add rdi, rdx
    rdi = v11832;

    // 0x18103a300: sub rcx, rdx
    rcx = v11863;

    // 0x18103a303: or r15, qword ptr [rbp - 0x28]
    r15 = v11545;

    // 0x18103a30b: add rcx, rdi
    rcx = v11871;

    // 0x18103a312: mov r14, qword ptr [rbp - 0xa8]
    r14 = v9056;

    // 0x18103a319: mov ecx, r14d
    rcx = t385;

    // 0x18103a31c: mov r11, qword ptr [rbp - 0xd8]
    r11 = v10687;

    // 0x18103a323: sub rcx, r11
    rcx = v11920;

    // 0x18103a326: imul rcx, rsi
    rcx = v11924;

    // 0x18103a32a: add rcx, r11
    rcx = v11932;

    // 0x18103a32d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8965;

    // 0x18103a331: sub rdi, rcx
    rdi = t386;

    // 0x18103a334: mov rdx, rax
    rdx = v11790;

    // 0x18103a337: imul rdx, rdi
    rdx = t387;

    // 0x18103a33b: mov r8, qword ptr [rbp - 0x18]
    r8 = v10090;

    // 0x18103a33f: mov rsi, r8
    rsi = v11960;

    // 0x18103a342: sub rsi, rcx
    rsi = t388;

    // 0x18103a345: add rcx, rdx
    rcx = t389;

    // 0x18103a348: sub rsi, rdx
    rsi = t390;

    // 0x18103a34b: sub rdi, rdx
    rdi = t391;

    // 0x18103a356: add rcx, rsi
    rcx = v11972;

    // 0x18103a359: sub rdi, rsi
    rdi = v11988;

    // 0x18103a360: add rdi, rcx
    rdi = v12011;

    // 0x18103a367: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8978;

    // 0x18103a36e: sub rsi, r9
    rsi = t392;

    // 0x18103a371: imul rsi, rbx
    rsi = t393;

    // 0x18103a375: add rsi, r9
    rsi = t394;

    // 0x18103a378: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9030;

    // 0x18103a37f: sub rcx, rsi
    rcx = t395;

    // 0x18103a386: mov rdx, qword ptr [rbp - 0x110]
    rdx = v8991;

    // 0x18103a38d: mov r13, rdx
    r13 = v12086;

    // 0x18103a390: sub r13, rsi
    r13 = t396;

    // 0x18103a393: add rsi, rcx
    rsi = v12064;

    // 0x18103a396: sub r13, rcx
    r13 = v12090;

    // 0x18103a39d: add r13, rsi
    r13 = v12098;

    // 0x18103a3a0: sub rdx, r8
    rdx = t397;

    // 0x18103a3a3: mov rsi, rdx
    rsi = v12126;

    // 0x18103a3a9: mov dil, byte ptr [rbp - 1]
    rdi = t398;

    // 0x18103a3b0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v11081;

    // 0x18103a3b7: or rdx, qword ptr [rbp - 0xd0]
    rdx = t399;

    // 0x18103a3be: setne dl
    rdx = t400;

    // 0x18103a3c1: or dl, dil
    rdx = t401;

    // 0x18103a3c4: and dl, cl
    rdx = t402;

    // 0x18103a3c6: movzx ecx, dl
    rcx = t403;

    // 0x18103a3c9: or rcx, r15
    rcx = v12174;

    // 0x18103a3d0: imul rcx, rsi
    rcx = t404;

    // 0x18103a3d4: add rcx, r8
    rcx = t405;

    // 0x18103a3e5: mov r8, r11
    r8 = v11922;

    // 0x18103a3e8: xor r8, rdi
    r8 = v12217;

    // 0x18103a3ef: mov rcx, r8
    rcx = v12228;

    // 0x18103a3f6: mov rsi, r8
    rsi = v12228;

    // 0x18103a40a: mov r10, r11
    r10 = v11922;

    // 0x18103a40d: xor r10, r9
    r10 = v12257;

    // 0x18103a414: mov rcx, r10
    rcx = v12268;

    // 0x18103a41b: mov rdx, r10
    rdx = v12268;

    // 0x18103a44d: mov rdi, r11
    rdi = v11922;

    // 0x18103a450: xor rdi, rsi
    rdi = v12335;

    // 0x18103a457: mov rcx, rdi
    rcx = v12346;

    // 0x18103a45e: mov r9, rdi
    r9 = v12346;

    // 0x18103a47f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v10672;

    // 0x18103a486: sub r14, r12
    r14 = v11917;

    // 0x18103a49c: xor r11, r8
    r11 = v12428;

    // 0x18103a4a3: mov rcx, r11
    rcx = v12437;

    // 0x18103a4a6: mov rax, r11
    rax = v12437;

    // 0x18103a4ad: mov r9, r11
    r9 = v12437;

    // 0x18103a4c1: mov r10, qword ptr [rbp - 0x98]
    r10 = v10190;

    // 0x18103a4c8: mov r11, qword ptr [rbp - 0xe8]
    r11 = v10149;

    // 0x18103a4f1: or rcx, qword ptr [rbp - 0x100]
    rcx = v9630;

    // 0x18103a4f8: imul rcx, r14
    rcx = v12404;

    // 0x18103a4fc: add rcx, r12
    rcx = v12536;

    // 0x18103a4ff: or rbx, qword ptr [rbp - 0x58]
    rbx = v11796;

    // 0x18103a503: or rbx, qword ptr [rbp - 0x10]
    rbx = v12548;

    // 0x18103a507: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9004;

    // 0x18103a50b: sub rdx, rcx
    rdx = t406;

    // 0x18103a50e: imul rdx, rbx
    rdx = t407;

    // 0x18103a512: mov rax, qword ptr [rbp - 0xb0]
    rax = v9030;

    // 0x18103a519: sub rax, rcx
    rax = t408;

    // 0x18103a51c: sub rax, rdx
    rax = t409;

    // 0x18103a51f: add rdx, rcx
    rdx = t410;

    // 0x18103a526: add rdx, rax
    rdx = v12594;

    // 0x18103a52d: mov r12, qword ptr [rbp - 0x88]
    r12 = v9043;

    // 0x18103a534: mov edx, r12d
    rdx = t411;

    // 0x18103a537: and edx, 0xff0000
    rdx = t412;

    // 0x18103a542: mov eax, r12d
    rax = t413;

    // 0x18103a545: and eax, esi
    rax = t414;

    // 0x18103a547: mov rcx, r12
    rcx = v12625;

    // 0x18103a54a: shr rcx, 0x18
    rcx = t415;

    // 0x18103a54e: and esi, ecx
    rsi = t416;

    // 0x18103a550: shl esi, 8
    rsi = t417;

    // 0x18103a553: shr edx, 0x10
    rdx = t418;

    // 0x18103a556: or edx, esi
    rdx = t419;

    // 0x18103a558: shl ecx, 8
    rcx = t420;

    // 0x18103a55b: and ecx, 0xfff00000
    rcx = t421;

    // 0x18103a561: or ecx, edx
    rcx = t422;

    // 0x18103a563: shl eax, 8
    rax = t423;

    // 0x18103a566: mov esi, r12d
    rsi = t424;

    // 0x18103a569: shl esi, 8
    rsi = t425;

    // 0x18103a56c: and esi, 0xf00000
    rsi = t426;

    // 0x18103a572: or esi, eax
    rsi = t427;

    // 0x18103a574: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8783;

    // 0x18103a57b: mov rdi, r9
    rdi = v12751;

    // 0x18103a58d: mov ebx, esi
    rbx = t427;

    // 0x18103a58f: shr ebx, 1
    rbx = t428;

    // 0x18103a593: adc ecx, 0
    rcx = t429;

    // 0x18103a5a0: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v10313;

    // 0x18103a5ab: mov eax, ecx
    rax = t429;

    // 0x18103a5ad: shl eax, 0x17
    rax = t430;

    // 0x18103a5b0: or eax, ebx
    rax = t431;

    // 0x18103a5b2: lea r8d, [rdi + rax]
    r8 = t431;

    // 0x18103a5b8: mov esi, r8d
    rsi = t431;

    // 0x18103a5bb: sub r8d, eax
    r8 = t431;

    // 0x18103a5be: mov edi, r8d
    rdi = t431;

    // 0x18103a5c1: shl r8, 0x19
    r8 = t432;

    // 0x18103a5cd: or rax, r8
    rax = v12854;

    // 0x18103a5d0: and esi, r14d
    rsi = t433;

    // 0x18103a5d3: and edi, r14d
    rdi = t434;

    // 0x18103a5d6: mov r8, r9
    r8 = v12751;

    // 0x18103a5dd: shr ecx, 2
    rcx = t435;

    // 0x18103a5e0: mov ebx, ecx
    rbx = t435;

    // 0x18103a5ed: adc cx, r8w
    rcx = t436;

    // 0x18103a5f1: sub ecx, ebx
    rcx = t437;

    // 0x18103a5f3: shl rcx, 0x32
    rcx = t438;

    // 0x18103a5f7: mov rsi, r9
    rsi = v12751;

    // 0x18103a5fd: sub esi, eax
    rsi = t439;

    // 0x18103a609: and rax, rdx
    rax = t440;

    // 0x18103a60c: or rax, rcx
    rax = t441;

    // 0x18103a619: and rcx, rax
    rcx = t442;

    // 0x18103a61c: shr rax, 0x26
    rax = t443;

    // 0x18103a620: imul ebx, eax, 0xb56
    rbx = t444;

    // 0x18103a630: mul rdx
    rax = t445;
    rdx = t446;

    // 0x18103a633: mov r8, rax
    r8 = v13024;

    // 0x18103a636: mov rdi, rdx
    rdi = v13025;

    // 0x18103a643: mov rax, rcx
    rax = v13003;

    // 0x18103a646: mul rdx
    rax = t447;
    rdx = t448;

    // 0x18103a649: add edi, ebx
    rdi = t449;

    // 0x18103a64b: add esi, edx
    rsi = t450;

    // 0x18103a64d: add rax, r8
    rax = t451;

    // 0x18103a650: adc esi, edi
    rsi = t452;

    // 0x18103a657: mov edx, eax
    rdx = t453;

    // 0x18103a659: and edx, ecx
    rdx = t454;

    // 0x18103a65b: add edx, edx
    rdx = t455;

    // 0x18103a65d: lea ebx, [rax + rcx]
    rbx = t456;

    // 0x18103a660: and ebx, r14d
    rbx = t457;

    // 0x18103a663: neg edx
    rdx = t458;

    // 0x18103a665: lea edi, [rax + rdx]
    rdi = t459;

    // 0x18103a668: add edi, 0x460cb9
    rdi = t460;

    // 0x18103a66e: and edi, r14d
    rdi = t461;

    // 0x18103a671: mov r8, rax
    r8 = v13060;

    // 0x18103a674: shr r8, 0x19
    r8 = t462;

    // 0x18103a678: mov rdx, rax
    rdx = v13060;

    // 0x18103a67b: shr rdx, 0x18
    rdx = t463;

    // 0x18103a67f: and edx, 0x9c4e30
    rdx = t464;

    // 0x18103a68a: setb r10b
    r10 = t465;

    // 0x18103a693: seta r11b
    r11 = t466;

    // 0x18103a697: add r8d, r10d
    r8 = t467;

    // 0x18103a6a0: lea ecx, [r8 + r15]
    rcx = t468;

    // 0x18103a6a4: mov ebx, ecx
    rbx = t468;

    // 0x18103a6a6: and ebx, r14d
    rbx = t469;

    // 0x18103a6a9: sub ecx, edx
    rcx = t470;

    // 0x18103a6ab: sub ecx, r11d
    rcx = t471;

    // 0x18103a6ae: mov r9d, ecx
    r9 = t471;

    // 0x18103a6b1: and r9d, r14d
    r9 = t472;

    // 0x18103a6b4: shl rcx, 0x19
    rcx = t473;

    // 0x18103a6b8: or rcx, rdi
    rcx = t474;

    // 0x18103a6bb: shl esi, 0xe
    rsi = t475;

    // 0x18103a6be: mov rdi, rax
    rdi = v13060;

    // 0x18103a6c1: shr rdi, 0x32
    rdi = t476;

    // 0x18103a6c5: or edi, esi
    rdi = t477;

    // 0x18103a6c7: shr rax, 0x31
    rax = t478;

    // 0x18103a6cb: and eax, 0xd3a
    rax = t479;

    // 0x18103a6da: sete r14b
    r14 = t480;

    // 0x18103a6de: and r14d, r10d
    r14 = t481;

    // 0x18103a6e6: setb sil
    rsi = t482;

    // 0x18103a6ea: or esi, r14d
    rsi = t483;

    // 0x18103a6f3: mov r9, qword ptr [rbp - 0x118]
    r9 = v8651;

    // 0x18103a6fa: mov r10, qword ptr [rbp - 0x40]
    r10 = v11761;

    // 0x18103a701: mov rbx, qword ptr [rbp - 0x38]
    rbx = v11898;

    // 0x18103a709: mov rbx, qword ptr [rbp - 0x78]
    rbx = v12031;

    // 0x18103a718: mov rbx, qword ptr [rbp - 0x18]
    rbx = v12198;

    // 0x18103a723: mov rbx, qword ptr [rbp - 0x80]
    rbx = v12606;

    // 0x18103a72e: seta r8b
    r8 = t484;

    // 0x18103a732: or edx, r11d
    rdx = t485;

    // 0x18103a735: neg edx
    rdx = t486;

    // 0x18103a73f: sete bl
    rbx = t487;

    // 0x18103a742: and ebx, r11d
    rbx = t488;

    // 0x18103a745: or ebx, r8d
    rbx = t489;

    // 0x18103a748: or ebx, eax
    rbx = t490;

    // 0x18103a74a: add esi, edi
    rsi = t491;

    // 0x18103a74c: sub esi, ebx
    rsi = t492;

    // 0x18103a758: and rcx, rax
    rcx = t493;

    // 0x18103a75b: add esi, 0x69d
    rsi = t494;

    // 0x18103a761: shl rsi, 0x32
    rsi = t495;

    // 0x18103a765: or rcx, rsi
    rcx = t496;

    // 0x18103a774: mov r8, qword ptr [rbp - 0x90]
    r8 = v10749;

    // 0x18103a77b: or rax, r8
    rax = v13574;

    // 0x18103a77e: sub r12, rcx
    r12 = t497;

    // 0x18103a781: imul r12, rax
    r12 = t498;

    // 0x18103a785: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10190;

    // 0x18103a78c: sub rdi, rcx
    rdi = t499;

    // 0x18103a78f: lea rax, [r12 + rcx]
    rax = t500;

    // 0x18103a793: sub rdi, r12
    rdi = t501;

    // 0x18103a7a5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8798;

    // 0x18103a7d2: imul esi, dword ptr [rbp - 0xa8]
    rsi = t502;

    // 0x18103a7d9: xor rsi, rcx
    rsi = t503;

    // 0x18103a7dc: sub rsi, rax
    rsi = t504;

    // 0x18103a7df: add rax, rdi
    rax = v13605;

    // 0x18103a7e2: sub rsi, rdi
    rsi = v13676;

    // 0x18103a7e5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11887;

    // 0x18103a7ed: add rsi, rax
    rsi = v13684;

    // 0x18103a7f7: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9069;

    // 0x18103a7fe: sub rdx, rcx
    rdx = t505;

    // 0x18103a80b: add rax, rdx
    rax = t506;

    // 0x18103a812: add rax, rcx
    rax = v13725;

    // 0x18103a82d: add rax, qword ptr [rbp - 0x48]
    rax = t507;

    // 0x18103a84a: imul rdi, qword ptr [rbp - 0x68]
    rdi = v13801;

    // 0x18103a85c: imul rax, r8
    rax = t508;

    // 0x18103a860: sub rdi, rax
    rdi = t509;

    // 0x18103a86d: add rcx, rdi
    rcx = t510;

    // 0x18103a875: sub rdi, rcx
    rdi = v13827;

    // 0x18103a882: add rdx, rdi
    rdx = t511;

    // 0x18103a88a: sub rdi, rdx
    rdi = v13849;

    // 0x18103a897: add rsi, rdi
    rsi = t512;

    // 0x18103a89f: sub rdi, rsi
    rdi = v13871;

    // 0x18103a8a2: mov r8, rdi
    r8 = v13893;

    // 0x18103a8af: add rdi, r8
    rdi = t513;

    // 0x18103a8b7: add rax, qword ptr [rbp - 0x128]
    rax = t514;

    // 0x18103a8be: add rax, rcx
    rax = v13917;

    // 0x18103a8c1: add rax, rdx
    rax = v13925;

    // 0x18103a8c4: add rax, rsi
    rax = v13933;

    // 0x18103a8c7: add rax, rdi
    rax = v13941;

    // 0x18103a8d4: add rcx, rax
    rcx = t515;

    // 0x18103a8d7: add rcx, r10
    rcx = t516;

    // 0x18103a8da: mov r12, r9
    r12 = v13369;

    // 0x18103a8e4: pop rbp
    rbp = v7771;

    // 0x18039c497: mov rsp, r12
    rsp = v13975;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8029;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13384;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13397;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12118;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7920;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7737;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13421;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13434;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8225;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7751;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8032;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7761;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13706;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7771;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v13749;

    // 0x18039c4a7: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t517;
    *(uint8_t*)0x7fff001fee4e = t518;
    *(uint8_t*)0x7fff001fee4d = t519;
    *(uint8_t*)0x7fff001fee4c = t520;
    *(uint8_t*)0x7fff001fee4b = t521;
    *(uint8_t*)0x7fff001fee4a = t522;
    *(uint8_t*)0x7fff001fee49 = t523;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t524;
    *(uint8_t*)0x7fff001fee7e = t525;
    *(uint8_t*)0x7fff001fee7d = t526;
    *(uint8_t*)0x7fff001fee7c = t527;
    *(uint8_t*)0x7fff001fee7b = t528;
    *(uint8_t*)0x7fff001fee7a = t529;
    *(uint8_t*)0x7fff001fee79 = t530;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t531;
    *(uint8_t*)0x7fff001fee26 = t532;
    *(uint8_t*)0x7fff001fee25 = t533;
    *(uint8_t*)0x7fff001fee24 = t534;
    *(uint8_t*)0x7fff001fee23 = t535;
    *(uint8_t*)0x7fff001fee22 = t536;
    *(uint8_t*)0x7fff001fee21 = t537;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t538;
    *(uint8_t*)0x7fff001feebe = t539;
    *(uint8_t*)0x7fff001feebd = t540;
    *(uint8_t*)0x7fff001feebc = t541;
    *(uint8_t*)0x7fff001feebb = t542;
    *(uint8_t*)0x7fff001feeba = t543;
    *(uint8_t*)0x7fff001feeb9 = t544;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t545;
    *(uint8_t*)0x7fff001feec6 = t546;
    *(uint8_t*)0x7fff001feec5 = t547;
    *(uint8_t*)0x7fff001feec4 = t548;
    *(uint8_t*)0x7fff001feec3 = t549;
    *(uint8_t*)0x7fff001feec2 = t550;
    *(uint8_t*)0x7fff001feec1 = t551;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t552;
    *(uint8_t*)0x7fff001feee6 = t553;
    *(uint8_t*)0x7fff001feee5 = t554;
    *(uint8_t*)0x7fff001feee4 = t555;
    *(uint8_t*)0x7fff001feee3 = t556;
    *(uint8_t*)0x7fff001feee2 = t557;
    *(uint8_t*)0x7fff001feee1 = t558;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t559;
    *(uint8_t*)0x7fff001feefe = t560;
    *(uint8_t*)0x7fff001feefd = t561;
    *(uint8_t*)0x7fff001feefc = t562;
    *(uint8_t*)0x7fff001feefb = t563;
    *(uint8_t*)0x7fff001feefa = t564;
    *(uint8_t*)0x7fff001feef9 = t565;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t566;
    *(uint8_t*)0x7fff001fef0e = t567;
    *(uint8_t*)0x7fff001fef0d = t568;
    *(uint8_t*)0x7fff001fef0c = t569;
    *(uint8_t*)0x7fff001fef0b = t570;
    *(uint8_t*)0x7fff001fef0a = t571;
    *(uint8_t*)0x7fff001fef09 = t572;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t573;
    *(uint8_t*)0x7fff001fef36 = t574;
    *(uint8_t*)0x7fff001fef35 = t575;
    *(uint8_t*)0x7fff001fef34 = t576;
    *(uint8_t*)0x7fff001fef33 = t577;
    *(uint8_t*)0x7fff001fef32 = t578;
    *(uint8_t*)0x7fff001fef31 = t579;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t580;
    *(uint8_t*)0x7fff001fef66 = t581;
    *(uint8_t*)0x7fff001fef65 = t582;
    *(uint8_t*)0x7fff001fef64 = t583;
    *(uint8_t*)0x7fff001fef63 = t584;
    *(uint8_t*)0x7fff001fef62 = t585;
    *(uint8_t*)0x7fff001fef61 = t586;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t587;
    *(uint8_t*)0x7fff001fef7e = t588;
    *(uint8_t*)0x7fff001fef7d = t589;
    *(uint8_t*)0x7fff001fef7c = t590;
    *(uint8_t*)0x7fff001fef7b = t591;
    *(uint8_t*)0x7fff001fef7a = t592;
    *(uint8_t*)0x7fff001fef79 = t593;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t594;
    *(uint8_t*)0x7fff001fefbe = t595;
    *(uint8_t*)0x7fff001fefbd = t596;
    *(uint8_t*)0x7fff001fefbc = t597;
    *(uint8_t*)0x7fff001fefbb = t598;
    *(uint8_t*)0x7fff001fefba = t599;
    *(uint8_t*)0x7fff001fefb9 = t600;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d1ee0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c3b0af: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c3b0bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180c3b0d2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180ac5aed: push rbp
    *(uint8_t*)0x7fff001fee37 = t594;
    *(uint8_t*)0x7fff001fee36 = t595;
    *(uint8_t*)0x7fff001fee35 = t596;
    *(uint8_t*)0x7fff001fee34 = t597;
    *(uint8_t*)0x7fff001fee33 = t598;
    *(uint8_t*)0x7fff001fee32 = t599;
    *(uint8_t*)0x7fff001fee31 = t600;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ac5b05: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x180ac5b22: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4ad19d39b6f1251;

    // 0x180ac5b29: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2846;

    // 0x180ac5b3c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4ad19d39b6f1252;

    // 0x180ac5b46: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2876;

    // 0x180ac5b52: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2891;

    // 0x180ac5b8b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t601;
    *(uint8_t*)0x7fff001fed66 = t602;
    *(uint8_t*)0x7fff001fed65 = t603;
    *(uint8_t*)0x7fff001fed64 = t604;
    *(uint8_t*)0x7fff001fed63 = t605;
    *(uint8_t*)0x7fff001fed62 = t606;
    *(uint8_t*)0x7fff001fed61 = t607;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x180ac5c2f: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t608;
    *(uint8_t*)0x7fff001fedae = t609;
    *(uint8_t*)0x7fff001fedad = t610;
    *(uint8_t*)0x7fff001fedac = t611;
    *(uint8_t*)0x7fff001fedab = t612;
    *(uint8_t*)0x7fff001fedaa = t613;
    *(uint8_t*)0x7fff001feda9 = t614;
    *(uint64_t*)0x7fff001feda8 = v3082;

    // 0x180ac5c84: cmp r11, rcx
    *(bytes<0>*)<sym> = t615;

    // 0x180ac5c90: and esi, edx
    *(bytes<0>*)<sym> = t616;

    // 0x180ac5c92: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t617;
    *(uint8_t*)0x7fff001fede6 = t618;
    *(uint8_t*)0x7fff001fede5 = t619;
    *(uint8_t*)0x7fff001fede4 = t620;
    *(uint8_t*)0x7fff001fede3 = t621;
    *(uint8_t*)0x7fff001fede2 = t622;
    *(uint8_t*)0x7fff001fede1 = t623;
    *(uint64_t*)0x7fff001fede0 = v3260;

    // 0x180ac5ca9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t624;
    *(uint8_t*)0x7fff001fed56 = t625;
    *(uint8_t*)0x7fff001fed55 = t626;
    *(uint8_t*)0x7fff001fed54 = t627;
    *(uint8_t*)0x7fff001fed53 = t628;
    *(uint8_t*)0x7fff001fed52 = t629;
    *(uint8_t*)0x7fff001fed51 = t630;
    *(uint64_t*)0x7fff001fed50 = v3284;

    // 0x180ac5cb4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3303;

    // 0x180ac5cbd: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t631;
    *(uint8_t*)0x7fff001fedee = t632;
    *(uint8_t*)0x7fff001feded = t633;
    *(uint8_t*)0x7fff001fedec = t634;
    *(uint8_t*)0x7fff001fedeb = t635;
    *(uint8_t*)0x7fff001fedea = t636;
    *(uint8_t*)0x7fff001fede9 = t637;
    *(uint64_t*)0x7fff001fede8 = v3316;

    // 0x180ac5cc9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t638;
    *(uint8_t*)0x7fff001fed8e = t639;
    *(uint8_t*)0x7fff001fed8d = t640;
    *(uint8_t*)0x7fff001fed8c = t641;
    *(uint8_t*)0x7fff001fed8b = t642;
    *(uint8_t*)0x7fff001fed8a = t643;
    *(uint8_t*)0x7fff001fed89 = t644;
    *(uint64_t*)0x7fff001fed88 = v3329;

    // 0x180ac5cd8: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3342;

    // 0x180ac5ce7: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t645;
    *(uint8_t*)0x7fff001fed96 = t646;
    *(uint8_t*)0x7fff001fed95 = t647;
    *(uint8_t*)0x7fff001fed94 = t648;
    *(uint8_t*)0x7fff001fed93 = t649;
    *(uint8_t*)0x7fff001fed92 = t650;
    *(uint8_t*)0x7fff001fed91 = t651;
    *(uint64_t*)0x7fff001fed90 = v3355;

    // 0x180ac5cf6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3368;

    // 0x180ac5d02: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3381;

    // 0x180ac5d22: mov r14d, r10d
    *(bytes<0>*)<sym> = t652;

    // 0x180ac5d25: and r14d, 0x3ffffffc
    *(bytes<0>*)<sym> = t653;

    // 0x180ac5d2c: lea esi, [r10 + r13]
    *(bytes<0>*)<sym> = t652;

    // 0x180ac5d35: and esi, edx
    *(bytes<0>*)<sym> = t654;

    // 0x180ac5d45: mov edi, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x180ac5d47: and edi, edx
    *(bytes<0>*)<sym> = t656;

    // 0x180ac5d4b: cmp r14d, esi
    *(bytes<0>*)<sym> = t657;

    // 0x180ac5d51: add r11d, eax
    *(bytes<0>*)<sym> = t658;

    // 0x180ac5d54: lea r15d, [r11 + rbx]
    *(bytes<0>*)<sym> = t659;

    // 0x180ac5d62: and ecx, edx
    *(bytes<0>*)<sym> = t660;

    // 0x180ac5d64: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x180ac5d7c: cmp edi, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x180ac5d81: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = t662;

    // 0x180ac5d94: movzx eax, al
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x180ac5dc3: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3633;

    // 0x180ac5e01: add r10d, r9d
    *(bytes<0>*)<sym> = t652;

    // 0x180ac5e04: and r10d, edx
    *(bytes<0>*)<sym> = t665;

    // 0x180ac5e10: cmp r14d, r10d
    *(bytes<0>*)<sym> = t666;

    // 0x180ac5e16: add ecx, eax
    *(bytes<0>*)<sym> = t667;

    // 0x180ac5e18: add ebx, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x180ac5e1a: and edx, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x180ac5e2a: cmp edi, edx
    *(bytes<0>*)<sym> = t670;

    // 0x180ac5e2f: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t671;

    // 0x180ac5e4c: movzx eax, al
    *(bytes<0>*)<sym> = t672;
    *(bytes<0>*)<sym> = t673;

    // 0x180ac5e6c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xff410b06523894bc;

    // 0x180ac5e8d: cmp eax, 0x68
    *(bytes<0>*)<sym> = 0x19edb3e;

    // 0x180ac5ea9: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0xbc7102;

    // 0x180ac5f6a: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4075;

    // 0x180ac5fbe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9dbf192ee07b1bde;

    // 0x180ac5fc7: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4319;

    // 0x180ac5fdf: imul r12d, dword ptr [rbp - 0xa8], 0x8bde42ff
    *(bytes<0>*)<sym> = t674;

    // 0x180ac600b: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t675;
    *(uint8_t*)0x7fff001fed6e = t676;
    *(uint8_t*)0x7fff001fed6d = t677;
    *(uint8_t*)0x7fff001fed6c = t678;
    *(uint8_t*)0x7fff001fed6b = t679;
    *(uint8_t*)0x7fff001fed6a = t680;
    *(uint8_t*)0x7fff001fed69 = t681;
    *(uint64_t*)0x7fff001fed68 = v4362;

    // 0x180ac6012: and r15d, edi
    *(bytes<0>*)<sym> = t682;

    // 0x180ac6015: and eax, edi
    *(bytes<0>*)<sym> = t682;

    // 0x180ac6017: and edx, edi
    *(bytes<0>*)<sym> = t682;

    // 0x180ac601f: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3898;

    // 0x180ac602e: shr edi, 0x14
    *(bytes<0>*)<sym> = t683;

    // 0x180ac6035: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ac603c: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ac6047: sub edi, r11d
    *(bytes<0>*)<sym> = t684;

    // 0x180ac604a: shl edi, 0x14
    *(bytes<0>*)<sym> = t685;

    // 0x180ac604d: or edi, edx
    *(bytes<0>*)<sym> = t686;

    // 0x180ac6053: sub edx, edi
    *(bytes<0>*)<sym> = t687;

    // 0x180ac605a: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001fed83 = t688;
    *(uint8_t*)0x7fff001fed82 = t689;
    *(uint8_t*)0x7fff001fed81 = t690;
    *(uint32_t*)0x7fff001fed80 = v4544;

    // 0x180ac60a5: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4642;

    // 0x180ac60e8: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t691;
    *(uint8_t*)0x7fff001fee2e = t692;
    *(uint8_t*)0x7fff001fee2d = t693;
    *(uint8_t*)0x7fff001fee2c = t694;
    *(uint8_t*)0x7fff001fee2b = t695;
    *(uint8_t*)0x7fff001fee2a = t696;
    *(uint8_t*)0x7fff001fee29 = t697;
    *(uint64_t*)0x7fff001fee28 = v4726;

    // 0x180ac611f: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t698;
    *(uint8_t*)0x7fff001fedbe = t699;
    *(uint8_t*)0x7fff001fedbd = t700;
    *(uint8_t*)0x7fff001fedbc = t701;
    *(uint8_t*)0x7fff001fedbb = t702;
    *(uint8_t*)0x7fff001fedba = t703;
    *(uint8_t*)0x7fff001fedb9 = t704;
    *(uint64_t*)0x7fff001fedb8 = v4802;

    // 0x180ac61d3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t705;
    *(uint8_t*)0x7fff001fee16 = t706;
    *(uint8_t*)0x7fff001fee15 = t707;
    *(uint8_t*)0x7fff001fee14 = t708;
    *(uint8_t*)0x7fff001fee13 = t709;
    *(uint8_t*)0x7fff001fee12 = t710;
    *(uint8_t*)0x7fff001fee11 = t711;
    *(uint64_t*)0x7fff001fee10 = v5011;

    // 0x180ac6219: mov qword ptr [r10 + rsi], r15
    *(uint64_t*)0x7fff001fed80 = v5096;

    // 0x180ac6231: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd5f75f72f71e04c3;

    // 0x180ac6241: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5141;

    // 0x180ac6271: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5210;

    // 0x180ac6347: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v5453;

    // 0x180ac6395: mov qword ptr [r12 + rcx], r15
    *(uint64_t*)0x7fff001fed80 = v5096;

    // 0x180ac63b0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1f00643679d3d1e;

    // 0x180ac63c5: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5592;

    // 0x180ac63fb: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t712;
    *(uint8_t*)0x7fff001fedd6 = t713;
    *(uint8_t*)0x7fff001fedd5 = t714;
    *(uint8_t*)0x7fff001fedd4 = t715;
    *(uint8_t*)0x7fff001fedd3 = t716;
    *(uint8_t*)0x7fff001fedd2 = t717;
    *(uint8_t*)0x7fff001fedd1 = t718;
    *(uint64_t*)0x7fff001fedd0 = v5485;

    // 0x180ac6421: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5707;

    // 0x180ac652e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6036;

    // 0x180ac6539: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t719;
    *(uint8_t*)0x7fff001fee16 = t720;
    *(uint8_t*)0x7fff001fee15 = t721;
    *(uint8_t*)0x7fff001fee14 = t722;
    *(uint8_t*)0x7fff001fee13 = t723;
    *(uint8_t*)0x7fff001fee12 = t724;
    *(uint8_t*)0x7fff001fee11 = t725;
    *(uint64_t*)0x7fff001fee10 = v6053;

    // 0x180ac65e9: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t726;
    *(uint8_t*)0x7fff001fedc6 = t727;
    *(uint8_t*)0x7fff001fedc5 = t728;
    *(uint8_t*)0x7fff001fedc4 = t729;
    *(uint8_t*)0x7fff001fedc3 = t730;
    *(uint8_t*)0x7fff001fedc2 = t731;
    *(uint8_t*)0x7fff001fedc1 = t732;
    *(uint64_t*)0x7fff001fedc0 = v6286;

    // 0x180ac65fa: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6303;

    // 0x180ac660e: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t733;
    *(uint8_t*)0x7fff001fedce = t734;
    *(uint8_t*)0x7fff001fedcd = t735;
    *(uint8_t*)0x7fff001fedcc = t736;
    *(uint8_t*)0x7fff001fedcb = t737;
    *(uint8_t*)0x7fff001fedca = t738;
    *(uint8_t*)0x7fff001fedc9 = t739;
    *(uint64_t*)0x7fff001fedc8 = v6322;

    // 0x180ac6640: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6239;

    // 0x180ac664b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t740;
    *(uint8_t*)0x7fff001fee06 = t741;
    *(uint8_t*)0x7fff001fee05 = t742;
    *(uint8_t*)0x7fff001fee04 = t743;
    *(uint8_t*)0x7fff001fee03 = t744;
    *(uint8_t*)0x7fff001fee02 = t745;
    *(uint8_t*)0x7fff001fee01 = t746;
    *(uint64_t*)0x7fff001fee00 = v6440;

    // 0x180ac66a3: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v6534;

    // 0x180ac66b5: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6557;

    // 0x180ac66f7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t747;
    *(uint8_t*)0x7fff001fedfe = t748;
    *(uint8_t*)0x7fff001fedfd = t749;
    *(uint8_t*)0x7fff001fedfc = t750;
    *(uint8_t*)0x7fff001fedfb = t751;
    *(uint8_t*)0x7fff001fedfa = t752;
    *(uint8_t*)0x7fff001fedf9 = t753;
    *(uint64_t*)0x7fff001fedf8 = v6614;

    // 0x180ac6713: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6649;

    // 0x180ac672b: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6682;

    // 0x180ac6746: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6715;

    // 0x180ac6753: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v6730;

    // 0x180ac6771: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t754;
    *(uint8_t*)0x7fff001fee46 = t755;
    *(uint8_t*)0x7fff001fee45 = t756;
    *(uint8_t*)0x7fff001fee44 = t757;
    *(uint8_t*)0x7fff001fee43 = t758;
    *(uint8_t*)0x7fff001fee42 = t759;
    *(uint8_t*)0x7fff001fee41 = t760;
    *(uint64_t*)0x7fff001fee40 = v6783;

    // 0x180ac6774: mov qword ptr [rax + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v6773;

    // 0x180ac6835: shl edx, cl
    *(bytes<0>*)<sym> = t761;

    // 0x180ac6837: xor edx, esi
    *(bytes<0>*)<sym> = t762;

    // 0x180ac6846: shr esi, cl
    *(bytes<0>*)<sym> = t763;

    // 0x180ac684f: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t764;
    *(uint8_t*)0x7fff001feebe = t765;
    *(uint8_t*)0x7fff001feebd = t766;
    *(uint8_t*)0x7fff001feebc = t767;
    *(uint8_t*)0x7fff001feebb = t768;
    *(uint8_t*)0x7fff001feeba = t769;
    *(uint8_t*)0x7fff001feeb9 = t770;
    *(uint64_t*)0x7fff001feeb8 = v7026;

    // 0x180ac6853: xor esi, edx
    *(bytes<0>*)<sym> = t771;

    // 0x180ac686d: shl edx, cl
    *(bytes<0>*)<sym> = t772;

    // 0x180ac686f: xor edx, esi
    *(bytes<0>*)<sym> = t773;

    // 0x180ac69c8: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t774;
    *(uint8_t*)0x7fff001feec6 = t775;
    *(uint8_t*)0x7fff001feec5 = t776;
    *(uint8_t*)0x7fff001feec4 = t777;
    *(uint8_t*)0x7fff001feec3 = t778;
    *(uint8_t*)0x7fff001feec2 = t779;
    *(uint8_t*)0x7fff001feec1 = t780;
    *(uint64_t*)0x7fff001feec0 = v7525;

    // 0x180ac69d3: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t781;
    *(uint8_t*)0x7fff001fef66 = t782;
    *(uint8_t*)0x7fff001fef65 = t783;
    *(uint8_t*)0x7fff001fef64 = t784;
    *(uint8_t*)0x7fff001fef63 = t785;
    *(uint8_t*)0x7fff001fef62 = t786;
    *(uint8_t*)0x7fff001fef61 = t787;
    *(uint64_t*)0x7fff001fef60 = v7546;

    // 0x180ac69f2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t788;
    *(uint8_t*)0x7fff001fefde = t789;
    *(uint8_t*)0x7fff001fefdd = t790;
    *(uint8_t*)0x7fff001fefdc = t791;
    *(uint8_t*)0x7fff001fefdb = t792;
    *(uint8_t*)0x7fff001fefda = t793;
    *(uint8_t*)0x7fff001fefd9 = t794;
    *(uint64_t*)0x7fff001fefd8 = v7591;

    // 0x180ac69fe: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7610;

    // 0x18000fc42: push rsi
    *(uint8_t*)0x7fff001feff7 = t795;
    *(uint8_t*)0x7fff001feff6 = t796;
    *(uint8_t*)0x7fff001feff5 = t797;
    *(uint8_t*)0x7fff001feff4 = t798;
    *(uint8_t*)0x7fff001feff3 = t799;
    *(uint8_t*)0x7fff001feff2 = t800;
    *(uint8_t*)0x7fff001feff1 = t801;
    *(uint64_t*)0x7fff001feff0 = v7757;

    // 0x18000fc43: push rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v7715;

    // 0x18000fc44: push rbx
    *(uint8_t*)0x7fff001fefe7 = t802;
    *(uint8_t*)0x7fff001fefe6 = t803;
    *(uint8_t*)0x7fff001fefe5 = t804;
    *(uint8_t*)0x7fff001fefe4 = t805;
    *(uint8_t*)0x7fff001fefe3 = t806;
    *(uint8_t*)0x7fff001fefe2 = t807;
    *(uint8_t*)0x7fff001fefe1 = t808;
    *(uint64_t*)0x7fff001fefe0 = v7749;

    // 0x18000fce3: test r10, rcx
    *(bytes<0>*)<sym> = t809;

    // 0x18000fd16: cmp r10, rsi
    *(bytes<0>*)<sym> = t810;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8029;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t811;
    *(uint8_t*)0x7fff001fee36 = t812;
    *(uint8_t*)0x7fff001fee35 = t813;
    *(uint8_t*)0x7fff001fee34 = t814;
    *(uint8_t*)0x7fff001fee33 = t815;
    *(uint8_t*)0x7fff001fee32 = t816;
    *(uint8_t*)0x7fff001fee31 = t817;
    *(uint64_t*)0x7fff001fee30 = v8024;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t818;
    *(uint8_t*)0x7fff001fee2e = t819;
    *(uint8_t*)0x7fff001fee2d = t820;
    *(uint8_t*)0x7fff001fee2c = t821;
    *(uint8_t*)0x7fff001fee2b = t822;
    *(uint8_t*)0x7fff001fee2a = t823;
    *(uint8_t*)0x7fff001fee29 = t824;
    *(uint64_t*)0x7fff001fee28 = t254;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t825;
    *(uint8_t*)0x7fff001fee56 = t826;
    *(uint8_t*)0x7fff001fee55 = t827;
    *(uint8_t*)0x7fff001fee54 = t828;
    *(uint8_t*)0x7fff001fee53 = t829;
    *(uint8_t*)0x7fff001fee52 = t830;
    *(uint8_t*)0x7fff001fee51 = t824;
    *(uint64_t*)0x7fff001fee50 = v8087;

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
    *(uint8_t*)0x7fff001fee7f = t831;
    *(uint8_t*)0x7fff001fee7e = t832;
    *(uint8_t*)0x7fff001fee7d = t833;
    *(uint8_t*)0x7fff001fee7c = t834;
    *(uint8_t*)0x7fff001fee7b = t835;
    *(uint8_t*)0x7fff001fee7a = t836;
    *(uint8_t*)0x7fff001fee79 = t837;
    *(uint64_t*)0x7fff001fee78 = v8011;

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
    *(uint8_t*)0x7fff001fee2f = t811;
    *(uint8_t*)0x7fff001fee2e = t812;
    *(uint8_t*)0x7fff001fee2d = t813;
    *(uint8_t*)0x7fff001fee2c = t814;
    *(uint8_t*)0x7fff001fee2b = t815;
    *(uint8_t*)0x7fff001fee2a = t816;
    *(uint8_t*)0x7fff001fee29 = t817;
    *(uint64_t*)0x7fff001fee28 = v8101;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t838;
    *(uint8_t*)0x7fff001fee26 = t839;
    *(uint8_t*)0x7fff001fee25 = t840;
    *(uint8_t*)0x7fff001fee24 = t841;
    *(uint8_t*)0x7fff001fee23 = t842;
    *(uint8_t*)0x7fff001fee22 = t843;
    *(uint8_t*)0x7fff001fee21 = t844;
    *(uint64_t*)0x7fff001fee20 = v8026;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8212;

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
    *(uint8_t*)0x7fff001feebf = t845;
    *(uint8_t*)0x7fff001feebe = t846;
    *(uint8_t*)0x7fff001feebd = t847;
    *(uint8_t*)0x7fff001feebc = t848;
    *(uint8_t*)0x7fff001feebb = t849;
    *(uint8_t*)0x7fff001feeba = t850;
    *(uint8_t*)0x7fff001feeb9 = t851;
    *(uint64_t*)0x7fff001feeb8 = v7890;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t831;
    *(uint8_t*)0x7fff001feec6 = t832;
    *(uint8_t*)0x7fff001feec5 = t833;
    *(uint8_t*)0x7fff001feec4 = t834;
    *(uint8_t*)0x7fff001feec3 = t835;
    *(uint8_t*)0x7fff001feec2 = t836;
    *(uint8_t*)0x7fff001feec1 = t837;
    *(uint64_t*)0x7fff001feec0 = v8009;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t852;
    *(uint8_t*)0x7fff001feece = t853;
    *(uint8_t*)0x7fff001feecd = t854;
    *(uint8_t*)0x7fff001feecc = t855;
    *(uint8_t*)0x7fff001feecb = t856;
    *(uint8_t*)0x7fff001feeca = t857;
    *(uint8_t*)0x7fff001feec9 = t858;
    *(uint64_t*)0x7fff001feec8 = v7920;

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
    *(uint8_t*)0x7fff001feee7 = t859;
    *(uint8_t*)0x7fff001feee6 = t860;
    *(uint8_t*)0x7fff001feee5 = t861;
    *(uint8_t*)0x7fff001feee4 = t862;
    *(uint8_t*)0x7fff001feee3 = t863;
    *(uint8_t*)0x7fff001feee2 = t864;
    *(uint8_t*)0x7fff001feee1 = t865;
    *(uint64_t*)0x7fff001feee0 = v7737;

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
    *(uint8_t*)0x7fff001feeff = t866;
    *(uint8_t*)0x7fff001feefe = t867;
    *(uint8_t*)0x7fff001feefd = t868;
    *(uint8_t*)0x7fff001feefc = t869;
    *(uint8_t*)0x7fff001feefb = t870;
    *(uint8_t*)0x7fff001feefa = t871;
    *(uint8_t*)0x7fff001feef9 = t872;
    *(uint64_t*)0x7fff001feef8 = v7741;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t811;
    *(uint8_t*)0x7fff001fee36 = t812;
    *(uint8_t*)0x7fff001fee35 = t813;
    *(uint8_t*)0x7fff001fee34 = t814;
    *(uint8_t*)0x7fff001fee33 = t815;
    *(uint8_t*)0x7fff001fee32 = t816;
    *(uint8_t*)0x7fff001fee31 = t817;
    *(uint64_t*)0x7fff001fee30 = v8228;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8376;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t811;
    *(uint8_t*)0x7fff001fef0e = t812;
    *(uint8_t*)0x7fff001fef0d = t813;
    *(uint8_t*)0x7fff001fef0c = t814;
    *(uint8_t*)0x7fff001fef0b = t815;
    *(uint8_t*)0x7fff001fef0a = t816;
    *(uint8_t*)0x7fff001fef09 = t817;
    *(uint64_t*)0x7fff001fef08 = v7969;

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
    *(uint8_t*)0x7fff001fef37 = t873;
    *(uint8_t*)0x7fff001fef36 = t874;
    *(uint8_t*)0x7fff001fef35 = t875;
    *(uint8_t*)0x7fff001fef34 = t876;
    *(uint8_t*)0x7fff001fef33 = t877;
    *(uint8_t*)0x7fff001fef32 = t878;
    *(uint8_t*)0x7fff001fef31 = t879;
    *(uint64_t*)0x7fff001fef30 = v8225;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7751;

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
    *(uint8_t*)0x7fff001fef67 = t880;
    *(uint8_t*)0x7fff001fef66 = t881;
    *(uint8_t*)0x7fff001fef65 = t882;
    *(uint8_t*)0x7fff001fef64 = t883;
    *(uint8_t*)0x7fff001fef63 = t884;
    *(uint8_t*)0x7fff001fef62 = t885;
    *(uint8_t*)0x7fff001fef61 = t886;
    *(uint64_t*)0x7fff001fef60 = v8032;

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
    *(uint8_t*)0x7fff001fef7f = t887;
    *(uint8_t*)0x7fff001fef7e = t888;
    *(uint8_t*)0x7fff001fef7d = t889;
    *(uint8_t*)0x7fff001fef7c = t890;
    *(uint8_t*)0x7fff001fef7b = t891;
    *(uint8_t*)0x7fff001fef7a = t892;
    *(uint8_t*)0x7fff001fef79 = t893;
    *(uint64_t*)0x7fff001fef78 = v7761;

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
    *(uint8_t*)0x7fff001fefb7 = t811;
    *(uint8_t*)0x7fff001fefb6 = t812;
    *(uint8_t*)0x7fff001fefb5 = t813;
    *(uint8_t*)0x7fff001fefb4 = t814;
    *(uint8_t*)0x7fff001fefb3 = t815;
    *(uint8_t*)0x7fff001fefb2 = t816;
    *(uint8_t*)0x7fff001fefb1 = t817;
    *(uint64_t*)0x7fff001fefb0 = v8389;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t894;
    *(uint8_t*)0x7fff001fefbe = t895;
    *(uint8_t*)0x7fff001fefbd = t896;
    *(uint8_t*)0x7fff001fefbc = t897;
    *(uint8_t*)0x7fff001fefbb = t898;
    *(uint8_t*)0x7fff001fefba = t899;
    *(uint8_t*)0x7fff001fefb9 = t900;
    *(uint64_t*)0x7fff001fefb8 = v7771;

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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t901;
    *(uint8_t*)0x7fff001fefd6 = t902;
    *(uint8_t*)0x7fff001fefd5 = t903;
    *(uint8_t*)0x7fff001fefd4 = t904;
    *(uint8_t*)0x7fff001fefd3 = t905;
    *(uint8_t*)0x7fff001fefd2 = t906;
    *(uint8_t*)0x7fff001fefd1 = t907;
    *(uint64_t*)0x7fff001fefd0 = v8021;

    // 0x180403dee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8655;

    // 0x1809f0f5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8688;

    // 0x1809f0f70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8709;

    // 0x1810398d1: push rbp
    *(uint8_t*)0x7fff001fee37 = t894;
    *(uint8_t*)0x7fff001fee36 = t895;
    *(uint8_t*)0x7fff001fee35 = t896;
    *(uint8_t*)0x7fff001fee34 = t897;
    *(uint8_t*)0x7fff001fee33 = t898;
    *(uint8_t*)0x7fff001fee32 = t899;
    *(uint8_t*)0x7fff001fee31 = t900;
    *(uint64_t*)0x7fff001fee30 = v7771;

    // 0x1810398e0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x95;
    *(uint8_t*)0x7fff001fed7e = 0xb9;
    *(uint8_t*)0x7fff001fed7d = 0x77;
    *(uint8_t*)0x7fff001fed7c = 0x94;
    *(uint8_t*)0x7fff001fed7b = 0x22;
    *(uint8_t*)0x7fff001fed7a = 0x85;
    *(uint8_t*)0x7fff001fed79 = 0xfe;
    *(uint64_t*)0x7fff001fed78 = v8770;

    // 0x1810398ec: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8783;

    // 0x18103991a: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1efd3dc371a07063;

    // 0x18103991d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18103992d: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1efd3dc371a07064;

    // 0x181039954: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8840;

    // 0x181039967: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8907;

    // 0x181039981: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x29;
    *(uint8_t*)0x7fff001fed0e = 0x53;
    *(uint8_t*)0x7fff001fed0d = 0xe8;
    *(uint8_t*)0x7fff001fed0c = 0x60;
    *(uint8_t*)0x7fff001fed0b = 0x34;
    *(uint8_t*)0x7fff001fed0a = 0xc9;
    *(uint8_t*)0x7fff001fed09 = 0xbb;
    *(uint64_t*)0x7fff001fed08 = v8933;

    // 0x18103998d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t831;
    *(uint8_t*)0x7fff001fede6 = t832;
    *(uint8_t*)0x7fff001fede5 = t833;
    *(uint8_t*)0x7fff001fede4 = t834;
    *(uint8_t*)0x7fff001fede3 = t835;
    *(uint8_t*)0x7fff001fede2 = t836;
    *(uint8_t*)0x7fff001fede1 = t837;
    *(uint64_t*)0x7fff001fede0 = v8952;

    // 0x181039996: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t908;
    *(uint8_t*)0x7fff001fedbe = t909;
    *(uint8_t*)0x7fff001fedbd = t910;
    *(uint8_t*)0x7fff001fedbc = t911;
    *(uint8_t*)0x7fff001fedbb = t912;
    *(uint8_t*)0x7fff001fedba = t913;
    *(uint8_t*)0x7fff001fedb9 = t914;
    *(uint64_t*)0x7fff001fedb8 = v8965;

    // 0x1810399a2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t831;
    *(uint8_t*)0x7fff001fed2e = t832;
    *(uint8_t*)0x7fff001fed2d = t833;
    *(uint8_t*)0x7fff001fed2c = t834;
    *(uint8_t*)0x7fff001fed2b = t835;
    *(uint8_t*)0x7fff001fed2a = t836;
    *(uint8_t*)0x7fff001fed29 = t837;
    *(uint64_t*)0x7fff001fed28 = v8978;

    // 0x1810399b1: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t915;
    *(uint8_t*)0x7fff001fed26 = t916;
    *(uint8_t*)0x7fff001fed25 = t917;
    *(uint8_t*)0x7fff001fed24 = t918;
    *(uint8_t*)0x7fff001fed23 = t919;
    *(uint8_t*)0x7fff001fed22 = t920;
    *(uint8_t*)0x7fff001fed21 = t921;
    *(uint64_t*)0x7fff001fed20 = v8991;

    // 0x1810399c0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t811;
    *(uint8_t*)0x7fff001fedb6 = t812;
    *(uint8_t*)0x7fff001fedb5 = t813;
    *(uint8_t*)0x7fff001fedb4 = t814;
    *(uint8_t*)0x7fff001fedb3 = t815;
    *(uint8_t*)0x7fff001fedb2 = t816;
    *(uint8_t*)0x7fff001fedb1 = t817;
    *(uint64_t*)0x7fff001fedb0 = v9004;

    // 0x1810399cc: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v9017;

    // 0x1810399db: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t922;
    *(uint8_t*)0x7fff001fed86 = t923;
    *(uint8_t*)0x7fff001fed85 = t924;
    *(uint8_t*)0x7fff001fed84 = t925;
    *(uint8_t*)0x7fff001fed83 = t926;
    *(uint8_t*)0x7fff001fed82 = t927;
    *(uint8_t*)0x7fff001fed81 = t928;
    *(uint64_t*)0x7fff001fed80 = v9030;

    // 0x1810399ea: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t811;
    *(uint8_t*)0x7fff001fedae = t812;
    *(uint8_t*)0x7fff001fedad = t813;
    *(uint8_t*)0x7fff001fedac = t814;
    *(uint8_t*)0x7fff001fedab = t815;
    *(uint8_t*)0x7fff001fedaa = t816;
    *(uint8_t*)0x7fff001feda9 = t817;
    *(uint64_t*)0x7fff001feda8 = v9043;

    // 0x1810399f9: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t929;
    *(uint8_t*)0x7fff001fed8e = t930;
    *(uint8_t*)0x7fff001fed8d = t931;
    *(uint8_t*)0x7fff001fed8c = t932;
    *(uint8_t*)0x7fff001fed8b = t933;
    *(uint8_t*)0x7fff001fed8a = t934;
    *(uint8_t*)0x7fff001fed89 = t935;
    *(uint64_t*)0x7fff001fed88 = v9056;

    // 0x181039a08: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t936;
    *(uint8_t*)0x7fff001fed16 = t937;
    *(uint8_t*)0x7fff001fed15 = t938;
    *(uint8_t*)0x7fff001fed14 = t939;
    *(uint8_t*)0x7fff001fed13 = t940;
    *(uint8_t*)0x7fff001fed12 = t941;
    *(uint8_t*)0x7fff001fed11 = t942;
    *(uint64_t*)0x7fff001fed10 = v9069;

    // 0x181039b44: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181039b58: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181039b63: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v8651;

    // 0x181039b87: cmp r14d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x181039b95: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181039bcd: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9630;

    // 0x181039c57: cmp r10, 0x27
    *(bytes<0>*)<sym> = t943;

    // 0x181039c66: cmp r10, rbx
    *(bytes<0>*)<sym> = t944;

    // 0x181039c69: adc r12d, r14d
    *(bytes<0>*)<sym> = t945;

    // 0x181039c7c: cmp r10, rcx
    *(bytes<0>*)<sym> = t946;

    // 0x181039c7f: sbb r12d, 0
    *(bytes<0>*)<sym> = t947;

    // 0x181039c83: cmp rdi, rcx
    *(bytes<0>*)<sym> = t948;

    // 0x181039c89: adc edx, -1
    *(bytes<0>*)<sym> = t949;

    // 0x181039c96: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t950;
    *(uint8_t*)0x7fff001fee16 = t951;
    *(uint8_t*)0x7fff001fee15 = t952;
    *(uint8_t*)0x7fff001fee14 = t953;
    *(uint8_t*)0x7fff001fee13 = t954;
    *(uint8_t*)0x7fff001fee12 = t955;
    *(uint8_t*)0x7fff001fee11 = t956;
    *(uint64_t*)0x7fff001fee10 = v9918;

    // 0x181039ca6: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x8aab827dd2abac90;

    // 0x181039caf: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v9955;

    // 0x181039cbf: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xfc69b22bf1f64c22;

    // 0x181039cc5: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x181039cd2: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xfc69b22bf1f64c21;

    // 0x181039cd8: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181039d0e: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v10064;

    // 0x181039d19: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t957;
    *(uint8_t*)0x7fff001fee1e = t958;
    *(uint8_t*)0x7fff001fee1d = t959;
    *(uint8_t*)0x7fff001fee1c = t960;
    *(uint8_t*)0x7fff001fee1b = t961;
    *(uint8_t*)0x7fff001fee1a = t962;
    *(uint8_t*)0x7fff001fee19 = t963;
    *(uint64_t*)0x7fff001fee18 = v10090;

    // 0x181039d47: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xc7;
    *(uint8_t*)0x7fff001fed4e = 0x98;
    *(uint8_t*)0x7fff001fed4d = 0x27;
    *(uint8_t*)0x7fff001fed4c = 0x6;
    *(uint8_t*)0x7fff001fed4b = 0xbf;
    *(uint8_t*)0x7fff001fed4a = 0x36;
    *(uint8_t*)0x7fff001fed49 = 0xcd;
    *(uint64_t*)0x7fff001fed48 = v10149;

    // 0x181039d58: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x55;
    *(uint8_t*)0x7fff001fedd6 = 0xfa;
    *(uint8_t*)0x7fff001fedd5 = 0x82;
    *(uint8_t*)0x7fff001fedd4 = 0xb5;
    *(uint8_t*)0x7fff001fedd3 = 0xee;
    *(uint8_t*)0x7fff001fedd2 = 0x47;
    *(uint8_t*)0x7fff001fedd1 = 0x21;
    *(uint64_t*)0x7fff001fedd0 = v8798;

    // 0x181039d6c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xb6;
    *(uint8_t*)0x7fff001fed9e = 0xbc;
    *(uint8_t*)0x7fff001fed9d = 0x7c;
    *(uint8_t*)0x7fff001fed9c = 0x1c;
    *(uint8_t*)0x7fff001fed9b = 0xc9;
    *(uint8_t*)0x7fff001fed9a = 0x3;
    *(uint8_t*)0x7fff001fed99 = 0xe5;
    *(uint64_t*)0x7fff001fed98 = v10190;

    // 0x181039d9e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t964;
    *(uint8_t*)0x7fff001fedee = t965;
    *(uint8_t*)0x7fff001feded = t966;
    *(uint8_t*)0x7fff001fedec = t967;
    *(uint8_t*)0x7fff001fedeb = t968;
    *(uint8_t*)0x7fff001fedea = t969;
    *(uint8_t*)0x7fff001fede9 = t970;
    *(uint64_t*)0x7fff001fede8 = v10246;

    // 0x181039dd1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x88;
    *(uint8_t*)0x7fff001fed46 = 0x79;
    *(uint8_t*)0x7fff001fed45 = 0x88;
    *(uint8_t*)0x7fff001fed44 = 0xfc;
    *(uint8_t*)0x7fff001fed43 = 0xea;
    *(uint8_t*)0x7fff001fed42 = 0xe9;
    *(uint8_t*)0x7fff001fed41 = 0xe5;
    *(uint64_t*)0x7fff001fed40 = v10313;

    // 0x181039f07: cmp r13, rax
    *(bytes<0>*)<sym> = t971;

    // 0x181039f18: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10672;

    // 0x181039f2d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10687;

    // 0x181039f5f: movzx ecx, r8b
    *(bytes<0>*)<sym> = t972;
    *(bytes<0>*)<sym> = t973;

    // 0x181039f63: and edi, ecx
    *(bytes<0>*)<sym> = t974;

    // 0x181039f68: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t975;
    *(uint8_t*)0x7fff001feda6 = t976;
    *(uint8_t*)0x7fff001feda5 = t977;
    *(uint8_t*)0x7fff001feda4 = t978;
    *(uint8_t*)0x7fff001feda3 = t979;
    *(uint8_t*)0x7fff001feda2 = t980;
    *(uint8_t*)0x7fff001feda1 = t981;
    *(uint64_t*)0x7fff001feda0 = v10749;

    // 0x181039ff2: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t982;
    *(uint8_t*)0x7fff001fedfe = t983;
    *(uint8_t*)0x7fff001fedfd = t984;
    *(uint8_t*)0x7fff001fedfc = t985;
    *(uint8_t*)0x7fff001fedfb = t986;
    *(uint8_t*)0x7fff001fedfa = t987;
    *(uint8_t*)0x7fff001fedf9 = t988;
    *(uint64_t*)0x7fff001fedf8 = v10914;

    // 0x18103a005: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10942;

    // 0x18103a020: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t989;
    *(uint8_t*)0x7fff001fed66 = t990;
    *(uint8_t*)0x7fff001fed65 = t991;
    *(uint8_t*)0x7fff001fed64 = t992;
    *(uint8_t*)0x7fff001fed63 = t993;
    *(uint8_t*)0x7fff001fed62 = t994;
    *(uint8_t*)0x7fff001fed61 = t995;
    *(uint64_t*)0x7fff001fed60 = v10977;

    // 0x18103a057: mov qword ptr [r8 + rcx], rbx
    *(uint8_t*)0x7fff001fed07 = t811;
    *(uint8_t*)0x7fff001fed06 = t812;
    *(uint8_t*)0x7fff001fed05 = t813;
    *(uint8_t*)0x7fff001fed04 = t814;
    *(uint8_t*)0x7fff001fed03 = t815;
    *(uint8_t*)0x7fff001fed02 = t816;
    *(uint8_t*)0x7fff001fed01 = t817;
    *(uint64_t*)0x7fff001fed00 = v9866;

    // 0x18103a076: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t996;
    *(uint8_t*)0x7fff001fed6e = t997;
    *(uint8_t*)0x7fff001fed6d = t998;
    *(uint8_t*)0x7fff001fed6c = t999;
    *(uint8_t*)0x7fff001fed6b = t1000;
    *(uint8_t*)0x7fff001fed6a = t1001;
    *(uint8_t*)0x7fff001fed69 = t1002;
    *(uint64_t*)0x7fff001fed68 = v11081;

    // 0x18103a08d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11105;

    // 0x18103a0bd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t1003;
    *(uint8_t*)0x7fff001fedee = t1004;
    *(uint8_t*)0x7fff001feded = t1005;
    *(uint8_t*)0x7fff001fedec = t1006;
    *(uint8_t*)0x7fff001fedeb = t1007;
    *(uint8_t*)0x7fff001fedea = t1008;
    *(uint8_t*)0x7fff001fede9 = t1009;
    *(uint64_t*)0x7fff001fede8 = v11174;

    // 0x18103a0c1: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t1010;
    *(uint8_t*)0x7fff001fed76 = t1011;
    *(uint8_t*)0x7fff001fed75 = t1012;
    *(uint8_t*)0x7fff001fed74 = t1013;
    *(uint8_t*)0x7fff001fed73 = t1014;
    *(uint8_t*)0x7fff001fed72 = t1015;
    *(uint8_t*)0x7fff001fed71 = t1016;
    *(uint64_t*)0x7fff001fed70 = v10955;

    // 0x18103a0e4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11227;

    // 0x18103a1fb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11545;

    // 0x18103a242: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001fed07 = t1017;
    *(uint8_t*)0x7fff001fed06 = t1018;
    *(uint8_t*)0x7fff001fed05 = t1019;
    *(uint8_t*)0x7fff001fed04 = t1020;
    *(uint8_t*)0x7fff001fed03 = t1021;
    *(uint8_t*)0x7fff001fed02 = t1022;
    *(uint8_t*)0x7fff001fed01 = t1023;
    *(uint64_t*)0x7fff001fed00 = v11622;

    // 0x18103a296: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11635;

    // 0x18103a29d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t1024;
    *(uint8_t*)0x7fff001fedf6 = t1025;
    *(uint8_t*)0x7fff001fedf5 = t1026;
    *(uint8_t*)0x7fff001fedf4 = t1027;
    *(uint8_t*)0x7fff001fedf3 = t1028;
    *(uint8_t*)0x7fff001fedf2 = t1029;
    *(uint8_t*)0x7fff001fedf1 = t1030;
    *(uint64_t*)0x7fff001fedf0 = v11761;

    // 0x18103a30e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1031;
    *(uint8_t*)0x7fff001fedfe = t1032;
    *(uint8_t*)0x7fff001fedfd = t1033;
    *(uint8_t*)0x7fff001fedfc = t1034;
    *(uint8_t*)0x7fff001fedfb = t1035;
    *(uint8_t*)0x7fff001fedfa = t1036;
    *(uint8_t*)0x7fff001fedf9 = t1037;
    *(uint64_t*)0x7fff001fedf8 = v11898;

    // 0x18103a319: mov ecx, r14d
    *(bytes<0>*)<sym> = t1038;

    // 0x18103a34e: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11857;

    // 0x18103a363: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t1039;
    *(uint8_t*)0x7fff001fedbe = t1040;
    *(uint8_t*)0x7fff001fedbd = t1041;
    *(uint8_t*)0x7fff001fedbc = t1042;
    *(uint8_t*)0x7fff001fedbb = t1043;
    *(uint8_t*)0x7fff001fedba = t1044;
    *(uint8_t*)0x7fff001fedb9 = t1045;
    *(uint64_t*)0x7fff001fedb8 = v12031;

    // 0x18103a3c6: movzx ecx, dl
    *(bytes<0>*)<sym> = t1046;
    *(bytes<0>*)<sym> = t1047;

    // 0x18103a3cc: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11887;

    // 0x18103a3d7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1048;
    *(uint8_t*)0x7fff001fee1e = t1049;
    *(uint8_t*)0x7fff001fee1d = t1050;
    *(uint8_t*)0x7fff001fee1c = t1051;
    *(uint8_t*)0x7fff001fee1b = t1052;
    *(uint8_t*)0x7fff001fee1a = t1053;
    *(uint8_t*)0x7fff001fee19 = t1054;
    *(uint64_t*)0x7fff001fee18 = v12198;

    // 0x18103a4cf: mov qword ptr [rcx + r11], r10
    *(uint64_t*)0x7fff001fed00 = v12470;

    // 0x18103a4e9: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x936e00cc3e79003a;

    // 0x18103a529: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t1055;
    *(uint8_t*)0x7fff001fedb6 = t1056;
    *(uint8_t*)0x7fff001fedb5 = t1057;
    *(uint8_t*)0x7fff001fedb4 = t1058;
    *(uint8_t*)0x7fff001fedb3 = t1059;
    *(uint8_t*)0x7fff001fedb2 = t1060;
    *(uint8_t*)0x7fff001fedb1 = t1061;
    *(uint64_t*)0x7fff001fedb0 = v12606;

    // 0x18103a534: mov edx, r12d
    *(bytes<0>*)<sym> = t1062;

    // 0x18103a537: and edx, 0xff0000
    *(bytes<0>*)<sym> = t1063;

    // 0x18103a542: mov eax, r12d
    *(bytes<0>*)<sym> = t1062;

    // 0x18103a545: and eax, esi
    *(bytes<0>*)<sym> = t1064;

    // 0x18103a54e: and esi, ecx
    *(bytes<0>*)<sym> = t1065;

    // 0x18103a550: shl esi, 8
    *(bytes<0>*)<sym> = t1066;

    // 0x18103a553: shr edx, 0x10
    *(bytes<0>*)<sym> = t1067;

    // 0x18103a556: or edx, esi
    *(bytes<0>*)<sym> = t1068;

    // 0x18103a558: shl ecx, 8
    *(bytes<0>*)<sym> = t1069;

    // 0x18103a55b: and ecx, 0xfff00000
    *(bytes<0>*)<sym> = t1070;

    // 0x18103a561: or ecx, edx
    *(bytes<0>*)<sym> = t1071;

    // 0x18103a563: shl eax, 8
    *(bytes<0>*)<sym> = t1072;

    // 0x18103a566: mov esi, r12d
    *(bytes<0>*)<sym> = t1062;

    // 0x18103a569: shl esi, 8
    *(bytes<0>*)<sym> = t1073;

    // 0x18103a56c: and esi, 0xf00000
    *(bytes<0>*)<sym> = t1074;

    // 0x18103a572: or esi, eax
    *(bytes<0>*)<sym> = t1075;

    // 0x18103a58f: shr ebx, 1
    *(bytes<0>*)<sym> = t1076;

    // 0x18103a591: cmp esi, eax
    *(bytes<0>*)<sym> = t1077;

    // 0x18103a593: adc ecx, 0
    *(bytes<0>*)<sym> = t1078;

    // 0x18103a5a7: mov qword ptr [rax + rsi], r10
    *(uint8_t*)0x7fff001fed07 = 0xb6;
    *(uint8_t*)0x7fff001fed06 = 0xbc;
    *(uint8_t*)0x7fff001fed05 = 0x7c;
    *(uint8_t*)0x7fff001fed04 = 0x1c;
    *(uint8_t*)0x7fff001fed03 = 0xc9;
    *(uint8_t*)0x7fff001fed02 = 0x3;
    *(uint8_t*)0x7fff001fed01 = 0xe5;
    *(uint64_t*)0x7fff001fed00 = v12470;

    // 0x18103a5ad: shl eax, 0x17
    *(bytes<0>*)<sym> = t1079;

    // 0x18103a5b0: or eax, ebx
    *(bytes<0>*)<sym> = t1080;

    // 0x18103a5d0: and esi, r14d
    *(bytes<0>*)<sym> = t1081;

    // 0x18103a5d3: and edi, r14d
    *(bytes<0>*)<sym> = t1081;

    // 0x18103a5dd: shr ecx, 2
    *(bytes<0>*)<sym> = t1082;

    // 0x18103a5e5: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18103a5eb: cmp esi, edx
    *(bytes<0>*)<sym> = v12877;

    // 0x18103a5f1: sub ecx, ebx
    *(bytes<0>*)<sym> = t1083;

    // 0x18103a5fd: sub esi, eax
    *(bytes<0>*)<sym> = t1084;

    // 0x18103a620: imul ebx, eax, 0xb56
    *(bytes<0>*)<sym> = t1085;

    // 0x18103a649: add edi, ebx
    *(bytes<0>*)<sym> = t1086;

    // 0x18103a64b: add esi, edx
    *(bytes<0>*)<sym> = t1087;

    // 0x18103a650: adc esi, edi
    *(bytes<0>*)<sym> = t1088;

    // 0x18103a657: mov edx, eax
    *(bytes<0>*)<sym> = t1089;

    // 0x18103a659: and edx, ecx
    *(bytes<0>*)<sym> = t1090;

    // 0x18103a65b: add edx, edx
    *(bytes<0>*)<sym> = t1091;

    // 0x18103a65d: lea ebx, [rax + rcx]
    *(bytes<0>*)<sym> = t1092;

    // 0x18103a660: and ebx, r14d
    *(bytes<0>*)<sym> = t1093;

    // 0x18103a663: neg edx
    *(bytes<0>*)<sym> = t1094;

    // 0x18103a665: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t1095;

    // 0x18103a668: add edi, 0x460cb9
    *(bytes<0>*)<sym> = t1096;

    // 0x18103a66e: and edi, r14d
    *(bytes<0>*)<sym> = t1097;

    // 0x18103a67f: and edx, 0x9c4e30
    *(bytes<0>*)<sym> = t1098;

    // 0x18103a688: cmp ebx, ecx
    *(bytes<0>*)<sym> = t1099;

    // 0x18103a691: cmp edi, ebx
    *(bytes<0>*)<sym> = t1100;

    // 0x18103a697: add r8d, r10d
    *(bytes<0>*)<sym> = t1101;

    // 0x18103a6a0: lea ecx, [r8 + r15]
    *(bytes<0>*)<sym> = t1102;

    // 0x18103a6a6: and ebx, r14d
    *(bytes<0>*)<sym> = t1103;

    // 0x18103a6a9: sub ecx, edx
    *(bytes<0>*)<sym> = t1104;

    // 0x18103a6ab: sub ecx, r11d
    *(bytes<0>*)<sym> = t1105;

    // 0x18103a6b1: and r9d, r14d
    *(bytes<0>*)<sym> = t1106;

    // 0x18103a6bb: shl esi, 0xe
    *(bytes<0>*)<sym> = t1107;

    // 0x18103a6c5: or edi, esi
    *(bytes<0>*)<sym> = t1108;

    // 0x18103a6cb: and eax, 0xd3a
    *(bytes<0>*)<sym> = t1109;

    // 0x18103a6d3: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t1110;

    // 0x18103a6de: and r14d, r10d
    *(bytes<0>*)<sym> = t1111;

    // 0x18103a6e3: cmp ebx, r15d
    *(bytes<0>*)<sym> = t1112;

    // 0x18103a6ea: or esi, r14d
    *(bytes<0>*)<sym> = t1113;

    // 0x18103a6f0: cmp r9d, ebx
    *(bytes<0>*)<sym> = t1114;

    // 0x18103a6fe: mov qword ptr [r9], r10
    *(uint8_t*)0x7fff001fee47 = t1115;
    *(uint8_t*)0x7fff001fee46 = t1116;
    *(uint8_t*)0x7fff001fee45 = t1117;
    *(uint8_t*)0x7fff001fee44 = t1118;
    *(uint8_t*)0x7fff001fee43 = t1119;
    *(uint8_t*)0x7fff001fee42 = t1120;
    *(uint8_t*)0x7fff001fee41 = t1121;
    *(uint64_t*)0x7fff001fee40 = v13371;

    // 0x18103a705: mov qword ptr [r9 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t1122;
    *(uint8_t*)0x7fff001fee7e = t1123;
    *(uint8_t*)0x7fff001fee7d = t1124;
    *(uint8_t*)0x7fff001fee7c = t1125;
    *(uint8_t*)0x7fff001fee7b = t1126;
    *(uint8_t*)0x7fff001fee7a = t1127;
    *(uint8_t*)0x7fff001fee79 = t1128;
    *(uint64_t*)0x7fff001fee78 = v13384;

    // 0x18103a70d: mov qword ptr [r9 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t1129;
    *(uint8_t*)0x7fff001feebe = t1130;
    *(uint8_t*)0x7fff001feebd = t1131;
    *(uint8_t*)0x7fff001feebc = t1132;
    *(uint8_t*)0x7fff001feebb = t1133;
    *(uint8_t*)0x7fff001feeba = t1134;
    *(uint8_t*)0x7fff001feeb9 = t1135;
    *(uint64_t*)0x7fff001feeb8 = v13397;

    // 0x18103a711: mov qword ptr [r9 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t1136;
    *(uint8_t*)0x7fff001feec6 = t1137;
    *(uint8_t*)0x7fff001feec5 = t1138;
    *(uint8_t*)0x7fff001feec4 = t1139;
    *(uint8_t*)0x7fff001feec3 = t1140;
    *(uint8_t*)0x7fff001feec2 = t1141;
    *(uint8_t*)0x7fff001feec1 = t1142;
    *(uint64_t*)0x7fff001feec0 = v12118;

    // 0x18103a71c: mov qword ptr [r9 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t1143;
    *(uint8_t*)0x7fff001feefe = t1144;
    *(uint8_t*)0x7fff001feefd = t1145;
    *(uint8_t*)0x7fff001feefc = t1146;
    *(uint8_t*)0x7fff001feefb = t1147;
    *(uint8_t*)0x7fff001feefa = t1148;
    *(uint8_t*)0x7fff001feef9 = t1149;
    *(uint64_t*)0x7fff001feef8 = v13421;

    // 0x18103a727: mov qword ptr [r9 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t1150;
    *(uint8_t*)0x7fff001fef0e = t1151;
    *(uint8_t*)0x7fff001fef0d = t1152;
    *(uint8_t*)0x7fff001fef0c = t1153;
    *(uint8_t*)0x7fff001fef0b = t1154;
    *(uint8_t*)0x7fff001fef0a = t1155;
    *(uint8_t*)0x7fff001fef09 = t1156;
    *(uint64_t*)0x7fff001fef08 = v13434;

    // 0x18103a732: or edx, r11d
    *(bytes<0>*)<sym> = t1157;

    // 0x18103a735: neg edx
    *(bytes<0>*)<sym> = t1158;

    // 0x18103a739: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t1159;

    // 0x18103a742: and ebx, r11d
    *(bytes<0>*)<sym> = t1160;

    // 0x18103a745: or ebx, r8d
    *(bytes<0>*)<sym> = t1161;

    // 0x18103a748: or ebx, eax
    *(bytes<0>*)<sym> = t1162;

    // 0x18103a74a: add esi, edi
    *(bytes<0>*)<sym> = t1163;

    // 0x18103a74c: sub esi, ebx
    *(bytes<0>*)<sym> = t1164;

    // 0x18103a75b: add esi, 0x69d
    *(bytes<0>*)<sym> = t1165;

    // 0x18103a7d2: imul esi, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t1166;

    // 0x18103a7f0: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1167;
    *(uint8_t*)0x7fff001fefb6 = t1168;
    *(uint8_t*)0x7fff001fefb5 = t1169;
    *(uint8_t*)0x7fff001fefb4 = t1170;
    *(uint8_t*)0x7fff001fefb3 = t1171;
    *(uint8_t*)0x7fff001fefb2 = t1172;
    *(uint8_t*)0x7fff001fefb1 = t1173;
    *(uint64_t*)0x7fff001fefb0 = v13706;

    // 0x18103a815: mov qword ptr [r9 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = t1174;
    *(uint8_t*)0x7fff001fefd6 = t1175;
    *(uint8_t*)0x7fff001fefd5 = t1176;
    *(uint8_t*)0x7fff001fefd4 = t1177;
    *(uint8_t*)0x7fff001fefd3 = t1178;
    *(uint8_t*)0x7fff001fefd2 = t1179;
    *(uint8_t*)0x7fff001fefd1 = t1180;
    *(uint64_t*)0x7fff001fefd0 = v13749;

    // 0x18103a831: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1181;
    *(uint8_t*)0x7fff001fefde = t1182;
    *(uint8_t*)0x7fff001fefdd = t1183;
    *(uint8_t*)0x7fff001fefdc = t1184;
    *(uint8_t*)0x7fff001fefdb = t1185;
    *(uint8_t*)0x7fff001fefda = t1186;
    *(uint8_t*)0x7fff001fefd9 = t1187;
    *(uint64_t*)0x7fff001fefd8 = v13778;

    // 0x18039c49a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x18039c49f;

    // 0x18039c4a7: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x18039c4a9;

    // 0x1a749c4e30460cb9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1188;
    *(uint8_t*)0x1a749c4e30460cb9 = t1188;

    // 0x1a749c4e30460cbb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1189;
    *(uint8_t*)0x1a749c4e30460cb9 = t1189;

    // 0x1a749c4e30460cbd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1190;
    *(uint8_t*)0x1a749c4e30460cb9 = t1190;

    // 0x1a749c4e30460cbf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1191;
    *(uint8_t*)0x1a749c4e30460cb9 = t1191;

    // 0x1a749c4e30460cc1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1192;
    *(uint8_t*)0x1a749c4e30460cb9 = t1192;

    // 0x1a749c4e30460cc3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1193;
    *(uint8_t*)0x1a749c4e30460cb9 = t1193;

    // 0x1a749c4e30460cc5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1194;
    *(uint8_t*)0x1a749c4e30460cb9 = t1194;

    // 0x1a749c4e30460cc7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1195;
    *(uint8_t*)0x1a749c4e30460cb9 = t1195;

    // 0x1a749c4e30460cc9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1196;
    *(uint8_t*)0x1a749c4e30460cb9 = t1196;

    // 0x1a749c4e30460ccb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1197;
    *(uint8_t*)0x1a749c4e30460cb9 = t1197;

    // 0x1a749c4e30460ccd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1198;
    *(uint8_t*)0x1a749c4e30460cb9 = t1198;

    // 0x1a749c4e30460ccf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1199;
    *(uint8_t*)0x1a749c4e30460cb9 = t1199;

    // 0x1a749c4e30460cd1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1200;
    *(uint8_t*)0x1a749c4e30460cb9 = t1200;

    // 0x1a749c4e30460cd3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1201;
    *(uint8_t*)0x1a749c4e30460cb9 = t1201;

    // 0x1a749c4e30460cd5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1202;
    *(uint8_t*)0x1a749c4e30460cb9 = t1202;

    // 0x1a749c4e30460cd7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1203;
    *(uint8_t*)0x1a749c4e30460cb9 = t1203;

    // 0x1a749c4e30460cd9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1204;
    *(uint8_t*)0x1a749c4e30460cb9 = t1204;

    // 0x1a749c4e30460cdb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1205;
    *(uint8_t*)0x1a749c4e30460cb9 = t1205;

    // 0x1a749c4e30460cdd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1206;
    *(uint8_t*)0x1a749c4e30460cb9 = t1206;

    // 0x1a749c4e30460cdf: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1207;
    *(uint8_t*)0x1a749c4e30460cb9 = t1207;

    // 0x1a749c4e30460ce1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1208;
    *(uint8_t*)0x1a749c4e30460cb9 = t1208;

    // 0x1a749c4e30460ce3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1209;
    *(uint8_t*)0x1a749c4e30460cb9 = t1209;

    // 0x1a749c4e30460ce5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1210;
    *(uint8_t*)0x1a749c4e30460cb9 = t1210;

    // 0x1a749c4e30460ce7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1211;
    *(uint8_t*)0x1a749c4e30460cb9 = t1211;

    // 0x1a749c4e30460ce9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1212;
    *(uint8_t*)0x1a749c4e30460cb9 = t1212;

    // 0x1a749c4e30460ceb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1213;
    *(uint8_t*)0x1a749c4e30460cb9 = t1213;

    // 0x1a749c4e30460ced: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1214;
    *(uint8_t*)0x1a749c4e30460cb9 = t1214;

    // 0x1a749c4e30460cef: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1215;
    *(uint8_t*)0x1a749c4e30460cb9 = t1215;

    // 0x1a749c4e30460cf1: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1216;
    *(uint8_t*)0x1a749c4e30460cb9 = t1216;

    // 0x1a749c4e30460cf3: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1217;
    *(uint8_t*)0x1a749c4e30460cb9 = t1217;

    // 0x1a749c4e30460cf5: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1218;
    *(uint8_t*)0x1a749c4e30460cb9 = t1218;

    // 0x1a749c4e30460cf7: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1219;
    *(uint8_t*)0x1a749c4e30460cb9 = t1219;

    // 0x1a749c4e30460cf9: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1220;
    *(uint8_t*)0x1a749c4e30460cb9 = t1220;

    // 0x1a749c4e30460cfb: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1221;
    *(uint8_t*)0x1a749c4e30460cb9 = t1221;

    // 0x1a749c4e30460cfd: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1222;
    *(uint8_t*)0x1a749c4e30460cb9 = t1222;

    // 0x1a749c4e30460cff: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1223;
    *(uint8_t*)0x1a749c4e30460cb9 = t1223;

    // 0x1a749c4e30460d01: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1224;
    *(uint8_t*)0x1a749c4e30460cb9 = t1224;

    // 0x1a749c4e30460d03: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1225;
    *(uint8_t*)0x1a749c4e30460cb9 = t1225;

    // 0x1a749c4e30460d05: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1226;
    *(uint8_t*)0x1a749c4e30460cb9 = t1226;

    // 0x1a749c4e30460d07: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1227;
    *(uint8_t*)0x1a749c4e30460cb9 = t1227;

    // 0x1a749c4e30460d09: add byte ptr [rax], al
    *(uint8_t*)0x1a749c4e30460cb9 = t1228;
    *(uint8_t*)0x1a749c4e30460cb9 = t1228;
```
