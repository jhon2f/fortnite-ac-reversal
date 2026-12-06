# Devirtualized pseudocode — chain bdll_1803a65b7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a65b7` |
| seed | `0x8a4177eaed8dc05c` |
| insns_emulated | `2540` |
| expected_insns | `665` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2218 |
| raw mem_writes | 2951 |
| stmts after lifting | 5169 |
| constant-only writes before fold | 2899 |
| constant-only writes after fold  | 2899 |
| byte-stores coalesced | 301 |
| stmts killed by DCE | 2175 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2917 & v2915)
    t2 = (v2926 & v2915)
    t3 = (v2805 >> 0x26)
    t4 = zext<?>(v2972)
    t5 = (v2973 << 0x26)
    t6 = (v2981 | v2939)
    t7 = concat(extract<63:8>(v2054), 0x0)
    t8 = (v3022 ^ v3018)
    t9 = (v3024 * v3018)
   t10 = (v3035 >> 0x3c)
   t11 = (v3044 >> 0x20)
   t12 = (v3046 >> (zext<64>(extract<7:0>(v3037)) & 0x3f))
   t13 = (v3053 ^ v3031)
   t14 = (v3060 * v3018)
   t15 = (v3073 ^ v3071)
   t16 = (v3077 * v3071)
   t17 = (v3088 >> 0x3c)
   t18 = (v3097 >> 0x20)
   t19 = (v3099 >> (zext<64>(extract<7:0>(v3090)) & 0x3f))
   t20 = (v3106 ^ v3084)
   t21 = (v3113 * v3071)
   t22 = (v3120 ^ v3067)
   t23 = (v3131 ^ v3124)
   t24 = (v3153 ^ v3151)
   t25 = (v3168 * v3151)
   t26 = (v3179 >> 0x3c)
   t27 = (v3188 >> 0x20)
   t28 = (v3190 >> (zext<64>(extract<7:0>(v3181)) & 0x3f))
   t29 = (v3197 ^ v3175)
   t30 = (v3204 * v3151)
   t31 = (v3211 ^ v3067)
   t32 = (v3237 ^ v3235)
   t33 = (v3239 * v3235)
   t34 = (v3250 >> 0x3c)
   t35 = (v3259 >> 0x20)
   t36 = (v3261 >> (zext<64>(extract<7:0>(v3252)) & 0x3f))
   t37 = (v3275 ^ v3228)
   t38 = (v3268 ^ v3246)
   t39 = (v3295 * v3235)
   t40 = (v3302 ^ v3215)
   t41 = (v3353 ^ v3306)
   t42 = concat(extract<63:8>(v3155), 0x0)
   t43 = (v3789 | v3355)
   t44 = (v3791 | v3277)
   t45 = concat(extract<63:8>(v3798), ((v3803 == 0) ? 0x1 : 0x0))
   t46 = concat(extract<63:8>(v3798), (((v3803 == 0) ? 0x1 : 0x0) | 0x1))
   t47 = concat(extract<63:8>(v3798), ((((v3803 == 0) ? 0x1 : 0x0) | 0x1) & 0x6f))
   t48 = zext<?>(v3822)
   t49 = (v3832 * v3825)
   t50 = (v3838 + v3834)
   t51 = (v3840 * v2054)
   t52 = (v4384 ^ v4380)
   t53 = (v4386 * v4380)
   t54 = (v4397 >> 0x3c)
   t55 = (v4406 >> 0x20)
   t56 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t57 = (v4424 ^ v4422)
   t58 = (v4426 * v4422)
   t59 = (v4437 >> 0x3c)
   t60 = (v4446 >> 0x20)
   t61 = (v4448 >> (zext<64>(extract<7:0>(v4439)) & 0x3f))
   t62 = (v4415 ^ v4393)
   t63 = (v4462 * v4380)
   t64 = (v4455 ^ v4433)
   t65 = (v4473 * v4422)
   t66 = (v4480 ^ v4469)
   t67 = (v4491 + v4484)
   t68 = (v4503 ^ v4501)
   t69 = (v4505 * v4501)
   t70 = (v4516 >> 0x3c)
   t71 = (v4525 >> 0x20)
   t72 = (v4527 >> (zext<64>(extract<7:0>(v4518)) & 0x3f))
   t73 = (v4534 ^ v4512)
   t74 = (v4541 * v4501)
   t75 = (v4548 ^ v4469)
   t76 = (v4559 ^ v4552)
   t77 = (v4570 ^ v4568)
   t78 = (v4583 * v4568)
   t79 = (v4594 >> 0x3c)
   t80 = (v4603 >> 0x20)
   t81 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
   t82 = (v4612 ^ v4590)
   t83 = (v4619 * v4568)
   t84 = (v4626 ^ v4469)
   t85 = (v4637 ^ v4630)
   t86 = (v4639 | v4561)
   t87 = concat(0x0, ((v4658 == 1) ? 0x1 : 0x0))
   t88 = (v4664 ^ v4662)
   t89 = (v4666 * v4662)
   t90 = (v4677 >> 0x3c)
   t91 = (v4686 >> 0x20)
   t92 = (v4688 >> (zext<64>(extract<7:0>(v4679)) & 0x3f))
   t93 = (v4695 ^ v4673)
   t94 = (v4702 * v4662)
   t95 = (v4709 ^ v4469)
   t96 = concat(0x0, ((v4735 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4739)
   t98 = (v4740 * v4493)
   t99 = (v4751 | v3133)
  t100 = (v4784 - v4747)
  t101 = (v4786 + 0x2e29e)
  t102 = (v4753 | v3355)
  t103 = concat(0x0, ((v4820 == 1) ? 0x1 : 0x0))
  t104 = (v4866 ^ v4864)
  t105 = (v4868 * v4864)
  t106 = (v4879 >> 0x3c)
  t107 = (v4888 >> 0x20)
  t108 = (v4890 >> (zext<64>(extract<7:0>(v4881)) & 0x3f))
  t109 = (v4897 ^ v4875)
  t110 = (v4924 * v4864)
  t111 = (v4931 ^ v3067)
  t112 = (v4961 - v4953)
  t113 = (v5011 + v4963)
  t114 = (v5027 - v5025)
  t115 = (v5052 - v4953)
  t116 = (v5104 + v5096)
  t117 = (v5025 + v4098)
  t118 = (v5130 + v5122)
  t119 = (v5198 - v5202)
  t120 = (v5204 + v5191)
  t121 = (v5220 + v5212)
  t122 = (v5244 - v5246)
  t123 = (v5270 - v5262)
  t124 = (v5288 - v5262)
  t125 = (v5335 + v5327)
  t126 = (v5548 - v5550)
  t127 = -(v5670)
  t128 = zext<?>(v5747)
  t129 = (v5748 ^ v5706)
  t130 = (v5752 - v5670)
  t131 = (v5853 + v5851)
  t132 = (v5725 - v5855)
  t133 = (v5873 + v5863)
  t134 = (v5883 + v5871)
  t135 = (v6037 + v5144)
  t136 = (v6964 - v6962)
  t137 = (v7129 ^ v7127)
  t138 = (v7131 * v7127)
  t139 = (v7142 >> 0x3c)
  t140 = (v7151 >> 0x20)
  t141 = (v7153 >> (zext<64>(extract<7:0>(v7144)) & 0x3f))
  t142 = (v7160 ^ v7138)
  t143 = (v6962 ^ v7174)
  t144 = (v7178 * v7174)
  t145 = (v7189 >> 0x3c)
  t146 = (v7198 >> 0x20)
  t147 = (v7200 >> (zext<64>(extract<7:0>(v7191)) & 0x3f))
  t148 = (v7167 * v7127)
  t149 = (v7207 ^ v7185)
  t150 = (v7218 * v7174)
  t151 = (v7231 ^ v7229)
  t152 = (v7244 * v7229)
  t153 = (v7255 >> 0x3c)
  t154 = (v7264 >> 0x20)
  t155 = (v7266 >> (zext<64>(extract<7:0>(v7257)) & 0x3f))
  t156 = (v7273 ^ v7251)
  t157 = (v7176 ^ v7287)
  t158 = (v7289 * v7287)
  t159 = (v7300 >> 0x3c)
  t160 = (v7309 >> 0x20)
  t161 = (v7311 >> (zext<64>(extract<7:0>(v7302)) & 0x3f))
  t162 = (v7280 * v7229)
  t163 = (v7318 ^ v7296)
  t164 = (v7329 * v7287)
  t165 = (v7225 ^ v7214)
  t166 = (v7325 ^ v7214)
  t167 = (v7336 ^ v7214)
  t168 = (v7372 ^ v7365)
  t169 = (v7385 ^ v7358)
  t170 = (v7398 ^ v7351)
  t171 = (v7415 ^ v7413)
  t172 = (v7417 * v7413)
  t173 = (v7428 >> 0x3c)
  t174 = (v7437 >> 0x20)
  t175 = (v7439 >> (zext<64>(extract<7:0>(v7430)) & 0x3f))
  t176 = (v7455 ^ v7453)
  t177 = (v7457 * v7453)
  t178 = (v7468 >> 0x3c)
  t179 = (v7477 >> 0x20)
  t180 = (v7479 >> (zext<64>(extract<7:0>(v7470)) & 0x3f))
  t181 = (v7446 ^ v7424)
  t182 = (v7493 * v7413)
  t183 = (v7486 ^ v7464)
  t184 = (v7504 * v7453)
  t185 = (v7511 ^ v7500)
  t186 = (v7522 ^ v7515)
  t187 = (v7533 ^ v7531)
  t188 = (v7546 * v7531)
  t189 = (v7557 >> 0x3c)
  t190 = (v7566 >> 0x20)
  t191 = (v7568 >> (zext<64>(extract<7:0>(v7559)) & 0x3f))
  t192 = (v7575 ^ v7553)
  t193 = (v7582 * v7531)
  t194 = (v7589 ^ v7500)
  t195 = (v7611 ^ v7604)
  t196 = (v7613 | v7524)
  t197 = concat(extract<63:8>(v7524), ((v7645 == 1) ? 0x1 : 0x0))
  t198 = (v7411 ^ v7649)
  t199 = (v7651 * v7649)
  t200 = (v7662 >> 0x3c)
  t201 = (v7671 >> 0x20)
  t202 = (v7673 >> (zext<64>(extract<7:0>(v7664)) & 0x3f))
  t203 = (v7680 ^ v7658)
  t204 = (v7687 * v7649)
  t205 = concat(extract<63:8>(v7524), 0x0)
  t206 = (v7694 ^ v7500)
  t207 = concat(0x0, ((v7720 == 1) ? 0x1 : 0x0))
  t208 = (v7400 | v7387)
  t209 = (v7746 | v7374)
  t210 = concat(extract<63:8>(v7658), ((v7804 == 0) ? 0x1 : 0x0))
  t211 = concat(extract<63:8>(v7658), (((v7804 == 0) ? 0x1 : 0x0) | 0x1))
  t212 = concat(extract<63:8>(v7658), ((((v7804 == 0) ? 0x1 : 0x0) | 0x1) & 0x93))
  t213 = zext<?>(v7823)
  t214 = (v7833 * v7826)
  t215 = (v7839 + v7835)
  t216 = (v7849 * v7826)
  t217 = (v7841 * v6185)
  t218 = (v7872 + v7851)
  t219 = (v8099 & v8095)
  t220 = (0x10 + v8097)
  t221 = (v8108 & v8095)
  t222 = (v8135 >> 0x23)
  t223 = zext<?>(v8152)
  t224 = (v8153 << 0x23)
  t225 = (v8161 | v8110)
  t226 = (v8168 - v8053)
  t227 = (v8175 - v8131)
  t228 = (v9392 ^ v9388)
  t229 = (v9394 * v9388)
  t230 = (v9405 >> 0x3c)
  t231 = (v9414 >> 0x20)
  t232 = (v9416 >> (zext<64>(extract<7:0>(v9407)) & 0x3f))
  t233 = (v9432 ^ v9430)
  t234 = (v9434 * v9430)
  t235 = (v9445 >> 0x3c)
  t236 = (v9454 >> 0x20)
  t237 = (v9456 >> (zext<64>(extract<7:0>(v9447)) & 0x3f))
  t238 = (v9423 ^ v9401)
  t239 = (v9470 * v9388)
  t240 = (v9463 ^ v9441)
  t241 = (v9481 * v9430)
  t242 = (v9477 ^ v9488)
  t243 = (v9499 + v9492)
  t244 = (v9522 ^ v9520)
  t245 = (v9524 * v9520)
  t246 = (v9535 >> 0x3c)
  t247 = (v9544 >> 0x20)
  t248 = (v9546 >> (zext<64>(extract<7:0>(v9537)) & 0x3f))
  t249 = (v9553 ^ v9531)
  t250 = (v9560 * v9520)
  t251 = (v9567 ^ v9488)
  t252 = (v9578 ^ v9571)
  t253 = (v9589 ^ v9587)
  t254 = (v9591 * v9587)
  t255 = (v9602 >> 0x3c)
  t256 = (v9611 >> 0x20)
  t257 = (v9613 >> (zext<64>(extract<7:0>(v9604)) & 0x3f))
  t258 = (v9620 ^ v9598)
  t259 = (v9627 * v9587)
  t260 = (v9634 ^ v9488)
  t261 = (v9645 ^ v9638)
  t262 = (v9647 | v9580)
  t263 = concat(0x0, ((v9689 == 1) ? 0x1 : 0x0))
  t264 = (v9699 ^ v9697)
  t265 = (v9703 * v9697)
  t266 = (v9714 >> 0x3c)
  t267 = (v9723 >> 0x20)
  t268 = (v9725 >> (zext<64>(extract<7:0>(v9716)) & 0x3f))
  t269 = (v9732 ^ v9710)
  t270 = (v9924 * v9697)
  t271 = (v9931 ^ v9488)
  t272 = concat(0x0, ((v9957 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v10093)
  t274 = (v10094 * v9501)
  t275 = (v10231 - v10141)
  t276 = (v10233 + 0x57625)
  t277 = (v10141 + v10530)
  t278 = (v10141 + v10249)
  t279 = (v10523 - v10545)
  t280 = (v10563 ^ v10561)
  t281 = (v10565 * v10561)
  t282 = (v10576 >> 0x3c)
  t283 = (v10585 >> 0x20)
  t284 = (v10587 >> (zext<64>(extract<7:0>(v10578)) & 0x3f))
  t285 = (v10601 + v10553)
  t286 = (v10594 ^ v10572)
  t287 = (v10611 * v10561)
  t288 = (v10618 ^ v7214)
  t289 = (v10683 - v10675)
  t290 = (v10710 - v10675)
  t291 = (v10728 + v10720)
  t292 = concat(0x9b67d0, ((v7392 == 1) ? 0x1 : 0x0))
  t293 = concat(0x9b67d0, (((v7392 == 1) ? 0x1 : 0x0) & ((v7405 == 1) ? 0x1 : 0x0)))
  t294 = concat(0x9b67d0, ((((v7392 == 1) ? 0x1 : 0x0) & ((v7405 == 1) ? 0x1 : 0x0)) & ((v7379 == 1) ? 0x1 : 0x0)))
  t295 = (v10756 ^ v10754)
  t296 = (v10758 * v10754)
  t297 = (v10769 >> 0x3c)
  t298 = (v10778 >> 0x20)
  t299 = (v10780 >> (zext<64>(extract<7:0>(v10771)) & 0x3f))
  t300 = zext<?>(v10795)
  t301 = (v10813 - v10675)
  t302 = (v10787 ^ v10765)
  t303 = (v10831 * v10754)
  t304 = (v10838 ^ v7500)
  t305 = (v10842 - v10675)
  t306 = (v10887 + v10879)
  t307 = (v10249 + v10532)
  t308 = (v10921 + v10935)
  t309 = (v10966 - v10968)
  t310 = (v11043 - v11027)
  t311 = (v11045 - v11039)
  t312 = (v11074 + v10968)
  t313 = (v11138 - v11136)
  t314 = (v11398 - v11400)
  t315 = (v11410 + v11400)
  t316 = (v11433 - v11435)
  t317 = (v11445 + v11435)
  t318 = (v11468 - v11470)
  t319 = (v11480 + v11470)
  t320 = concat(0x0, ((v7392 == 1) ? 0x1 : 0x0))
  t321 = concat(0x0, (((v7392 == 1) ? 0x1 : 0x0) & ((v7379 == 1) ? 0x1 : 0x0)))
  t322 = concat(0x0, ((((v7392 == 1) ? 0x1 : 0x0) & ((v7379 == 1) ? 0x1 : 0x0)) & ((v7405 == 1) ? 0x1 : 0x0)))
  t323 = zext<?>(v11838)
  t324 = (v12169 + v10622)
  t325 = (v12209 + v12207)
  t326 = (v12264 + v10532)
  t327 = (v12405 + v10945)
  t328 = (v12581 & v12579)
  t329 = (v12590 & v12579)
  t330 = (v12469 >> 0x26)
  t331 = zext<?>(v12636)
  t332 = (v12637 << 0x26)
  t333 = (v12645 | v12603)
  t334 = (v12686 ^ v12682)
  t335 = (v12688 * v12682)
  t336 = (v12699 >> 0x3c)
  t337 = (v12708 >> 0x20)
  t338 = (v12710 >> (zext<64>(extract<7:0>(v12701)) & 0x3f))
  t339 = (v12717 ^ v12695)
  t340 = (v12724 * v12682)
  t341 = (v12737 ^ v12735)
  t342 = (v12741 * v12735)
  t343 = (v12752 >> 0x3c)
  t344 = (v12761 >> 0x20)
  t345 = (v12763 >> (zext<64>(extract<7:0>(v12754)) & 0x3f))
  t346 = (v12770 ^ v12748)
  t347 = (v12777 * v12735)
  t348 = (v12784 ^ v12731)
  t349 = (v12795 ^ v12788)
  t350 = (v12817 ^ v12815)
  t351 = (v12832 * v12815)
  t352 = (v12843 >> 0x3c)
  t353 = (v12852 >> 0x20)
  t354 = (v12854 >> (zext<64>(extract<7:0>(v12845)) & 0x3f))
  t355 = (v12861 ^ v12839)
  t356 = (v12868 * v12815)
  t357 = (v12875 ^ v12731)
  t358 = (v12901 ^ v12899)
  t359 = (v12903 * v12899)
  t360 = (v12914 >> 0x3c)
  t361 = (v12923 >> 0x20)
  t362 = (v12925 >> (zext<64>(extract<7:0>(v12916)) & 0x3f))
  t363 = (v12939 ^ v12892)
  t364 = (v12932 ^ v12910)
  t365 = (v12959 * v12899)
  t366 = (v12966 ^ v12879)
  t367 = (v13017 ^ v12970)
  t368 = concat(extract<63:8>(v12819), 0x0)
  t369 = (v13453 | v13019)
  t370 = (v13455 | v12941)
  t371 = concat(extract<63:8>(v13462), ((v13467 == 0) ? 0x1 : 0x0))
  t372 = concat(extract<63:8>(v13462), (((v13467 == 0) ? 0x1 : 0x0) & 0x92))
  t373 = zext<?>(v13486)
  t374 = (v13496 * v13489)
  t375 = (v13502 + v13498)
  t376 = (v14048 ^ v14044)
  t377 = (v14050 * v14044)
  t378 = (v14061 >> 0x3c)
  t379 = (v14070 >> 0x20)
  t380 = (v14072 >> (zext<64>(extract<7:0>(v14063)) & 0x3f))
  t381 = (v14088 ^ v14086)
  t382 = (v14090 * v14086)
  t383 = (v14101 >> 0x3c)
  t384 = (v14110 >> 0x20)
  t385 = (v14112 >> (zext<64>(extract<7:0>(v14103)) & 0x3f))
  t386 = (v14079 ^ v14057)
  t387 = (v14126 * v14044)
  t388 = (v14119 ^ v14097)
  t389 = (v14137 * v14086)
  t390 = (v14144 ^ v14133)
  t391 = (v14155 + v14148)
  t392 = (v14167 ^ v14165)
  t393 = (v14169 * v14165)
  t394 = (v14180 >> 0x3c)
  t395 = (v14189 >> 0x20)
  t396 = (v14191 >> (zext<64>(extract<7:0>(v14182)) & 0x3f))
  t397 = (v14198 ^ v14176)
  t398 = (v14205 * v14165)
  t399 = (v14212 ^ v14133)
  t400 = (v14223 ^ v14216)
  t401 = (v14234 ^ v14232)
  t402 = (v14247 * v14232)
  t403 = (v14258 >> 0x3c)
  t404 = (v14267 >> 0x20)
  t405 = (v14269 >> (zext<64>(extract<7:0>(v14260)) & 0x3f))
  t406 = (v14276 ^ v14254)
  t407 = (v14283 * v14232)
  t408 = (v14290 ^ v14133)
  t409 = (v14301 ^ v14294)
  t410 = (v14303 | v14225)
  t411 = concat(0x0, ((v14322 == 1) ? 0x1 : 0x0))
  t412 = (v14328 ^ v14326)
  t413 = (v14330 * v14326)
  t414 = (v14341 >> 0x3c)
  t415 = (v14350 >> 0x20)
  t416 = (v14352 >> (zext<64>(extract<7:0>(v14343)) & 0x3f))
  t417 = (v14359 ^ v14337)
  t418 = (v14366 * v14326)
  t419 = (v14373 ^ v14133)
  t420 = concat(0x0, ((v14399 == 1) ? 0x1 : 0x0))
  t421 = zext<?>(v14403)
  t422 = (v14404 * v14157)
  t423 = (v14415 | v12797)
  t424 = (v14448 - v14411)
  t425 = (v14450 + 0x2e29e)
  t426 = (v14417 | v13019)
  t427 = concat(0x0, ((v14484 == 1) ? 0x1 : 0x0))
  t428 = (v14530 ^ v14528)
  t429 = (v14532 * v14528)
  t430 = (v14543 >> 0x3c)
  t431 = (v14552 >> 0x20)
  t432 = (v14554 >> (zext<64>(extract<7:0>(v14545)) & 0x3f))
  t433 = zext<?>(v14570)
  t434 = (v14561 ^ v14539)
  t435 = (v14589 * v14528)
  t436 = (v14596 ^ v12731)
  t437 = (v14466 + v14411)
  t438 = (v14626 - v14618)
  t439 = (v14676 + v14628)
  t440 = (v14678 * v14571)
  t441 = (v14618 + v14686)
  t442 = (v14692 - v14690)
  t443 = (v14717 - v14618)
  t444 = (v14745 - v14686)
  t445 = (v14769 + v14761)
  t446 = (v14690 + v13762)
  t447 = (v14795 + v14787)
  t448 = (v14863 - v14867)
  t449 = (v14869 + v14856)
  t450 = (v14885 + v14877)
  t451 = (v14909 - v14911)
  t452 = (v14921 + v14911)
  t453 = (v14935 - v14927)
  t454 = (v14937 * v14945)
  t455 = (v14953 - v14927)
  t456 = (v14927 + v14947)
  t457 = (v14976 - v14947)
  t458 = (v15000 + v14992)
  t459 = (v15074 * v15092)
  t460 = (v15092 | v14925)
  t461 = (v15265 * v15304)
  t462 = -(v15335)
  t463 = (v15345 | v14925)
  t464 = (v15347 * v15337)
  t465 = zext<?>(v15412)
  t466 = (v15413 ^ v15371)
  t467 = (v15417 - v15335)
  t468 = (v15424 - v15354)
  t469 = (v15444 + v15335)
  t470 = (v15518 + v15516)
  t471 = (v15390 - v15520)
  t472 = (v15538 + v15528)
  t473 = (v15548 + v15536)
  t474 = (v15516 + v15589)
  t475 = (v15599 + v15591)
  t476 = (v15642 * v14945)
  t477 = (v15636 - v15650)
  t478 = (v15662 + v15654)
  t479 = (v15676 + v15650)
  t480 = (v15700 + v15692)
  t481 = (v15702 + v14809)
  t482 = (v15866 * v15864)
  t483 = (v15872 >> 0x20)
  t484 = (v15881 >> 0x3c)
  t485 = (v15874 >> (zext<64>(extract<7:0>(v15883)) & 0x3f))
  t486 = (v15890 ^ v15868)
  t487 = (v15897 * v15864)
  t488 = (v15904 ^ v15752)
  t489 = (v15915 * v15908)
  t490 = (v15921 ^ v15917)
  t491 = (v15930 * v15908)
  t492 = (v15936 ^ v15932)
  t493 = (v15945 * v15908)
  t494 = (v15951 ^ v15947)
  t495 = (v15970 * v15862)
  t496 = extract<127:64>((zext<?>(v15970) * zext<?>(v15862)))
  t497 = extract<63:0>(bvudiv(concat(v15973, v15972), 0x0))
  t498 = extract<63:0>(bvurem(concat(v15973, v15972), 0x0))
  t499 = extract<63:56>(v2059)
  t500 = extract<55:48>(v2059)
  t501 = extract<47:40>(v2059)
  t502 = extract<39:32>(v2059)
  t503 = extract<31:24>(v2059)
  t504 = extract<23:16>(v2059)
  t505 = extract<15:8>(v2059)
  t506 = extract<63:56>(v2050)
  t507 = extract<55:48>(v2050)
  t508 = extract<47:40>(v2050)
  t509 = extract<39:32>(v2050)
  t510 = extract<31:24>(v2050)
  t511 = extract<23:16>(v2050)
  t512 = extract<15:8>(v2050)
  t513 = extract<63:56>(v2056)
  t514 = extract<55:48>(v2056)
  t515 = extract<47:40>(v2056)
  t516 = extract<39:32>(v2056)
  t517 = extract<31:24>(v2056)
  t518 = extract<23:16>(v2056)
  t519 = extract<15:8>(v2056)
  t520 = extract<63:56>(v2048)
  t521 = extract<55:48>(v2048)
  t522 = extract<47:40>(v2048)
  t523 = extract<39:32>(v2048)
  t524 = extract<31:24>(v2048)
  t525 = extract<23:16>(v2048)
  t526 = extract<15:8>(v2048)
  t527 = extract<63:56>(v2049)
  t528 = extract<55:48>(v2049)
  t529 = extract<47:40>(v2049)
  t530 = extract<39:32>(v2049)
  t531 = extract<31:24>(v2049)
  t532 = extract<23:16>(v2049)
  t533 = extract<15:8>(v2049)
  t534 = extract<63:56>(v2055)
  t535 = extract<55:48>(v2055)
  t536 = extract<47:40>(v2055)
  t537 = extract<39:32>(v2055)
  t538 = extract<31:24>(v2055)
  t539 = extract<23:16>(v2055)
  t540 = extract<15:8>(v2055)
  t541 = extract<63:56>(v2054)
  t542 = extract<55:48>(v2054)
  t543 = extract<47:40>(v2054)
  t544 = extract<39:32>(v2054)
  t545 = extract<31:24>(v2054)
  t546 = extract<23:16>(v2054)
  t547 = extract<15:8>(v2054)
  t548 = extract<63:56>(v2051)
  t549 = extract<55:48>(v2051)
  t550 = extract<47:40>(v2051)
  t551 = extract<39:32>(v2051)
  t552 = extract<31:24>(v2051)
  t553 = extract<23:16>(v2051)
  t554 = extract<15:8>(v2051)
  t555 = extract<63:56>(v2247)
  t556 = extract<55:48>(v2247)
  t557 = extract<47:40>(v2247)
  t558 = extract<39:32>(v2247)
  t559 = extract<31:24>(v2247)
  t560 = extract<23:16>(v2247)
  t561 = extract<15:8>(v2247)
  t562 = extract<63:56>(v2058)
  t563 = extract<55:48>(v2058)
  t564 = extract<47:40>(v2058)
  t565 = extract<39:32>(v2058)
  t566 = extract<31:24>(v2058)
  t567 = extract<23:16>(v2058)
  t568 = extract<15:8>(v2058)
  t569 = extract<63:56>(v2053)
  t570 = extract<55:48>(v2053)
  t571 = extract<47:40>(v2053)
  t572 = extract<39:32>(v2053)
  t573 = extract<31:24>(v2053)
  t574 = extract<23:16>(v2053)
  t575 = extract<15:8>(v2053)
  t576 = extract<63:56>(v2057)
  t577 = extract<55:48>(v2057)
  t578 = extract<47:40>(v2057)
  t579 = extract<39:32>(v2057)
  t580 = extract<31:24>(v2057)
  t581 = extract<23:16>(v2057)
  t582 = extract<15:8>(v2057)
  t583 = extract<63:56>(v2805)
  t584 = extract<55:48>(v2805)
  t585 = extract<47:40>(v2805)
  t586 = extract<39:32>(v2805)
  t587 = extract<31:24>(v2805)
  t588 = extract<23:16>(v2805)
  t589 = extract<15:8>(v2805)
  t590 = extract<31:0>(v2955)
  t591 = extract<63:56>(v2988)
  t592 = extract<55:48>(v2988)
  t593 = extract<47:40>(v2988)
  t594 = extract<39:32>(v2988)
  t595 = extract<31:24>(v2988)
  t596 = extract<23:16>(v2988)
  t597 = extract<15:8>(v2988)
  t598 = extract<63:56>(v3133)
  t599 = extract<55:48>(v3133)
  t600 = extract<47:40>(v3133)
  t601 = extract<39:32>(v3133)
  t602 = extract<31:24>(v3133)
  t603 = extract<23:16>(v3133)
  t604 = extract<15:8>(v3133)
  t605 = extract<63:56>(v3075)
  t606 = extract<55:48>(v3075)
  t607 = extract<47:40>(v3075)
  t608 = extract<39:32>(v3075)
  t609 = extract<31:24>(v3075)
  t610 = extract<23:16>(v3075)
  t611 = extract<15:8>(v3075)
  t612 = extract<63:56>(v3067)
  t613 = extract<55:48>(v3067)
  t614 = extract<47:40>(v3067)
  t615 = extract<39:32>(v3067)
  t616 = extract<31:24>(v3067)
  t617 = extract<23:16>(v3067)
  t618 = extract<15:8>(v3067)
  t619 = extract<63:56>(v3277)
  t620 = extract<55:48>(v3277)
  t621 = extract<47:40>(v3277)
  t622 = extract<39:32>(v3277)
  t623 = extract<31:24>(v3277)
  t624 = extract<23:16>(v3277)
  t625 = extract<15:8>(v3277)
  t626 = extract<63:56>(v3355)
  t627 = extract<55:48>(v3355)
  t628 = extract<47:40>(v3355)
  t629 = extract<39:32>(v3355)
  t630 = extract<31:24>(v3355)
  t631 = extract<23:16>(v3355)
  t632 = extract<15:8>(v3355)
  t633 = extract<63:56>(v3755)
  t634 = extract<55:48>(v3755)
  t635 = extract<47:40>(v3755)
  t636 = extract<39:32>(v3755)
  t637 = extract<31:24>(v3755)
  t638 = extract<23:16>(v3755)
  t639 = extract<15:8>(v3755)
  t640 = ((((v3803 == 0) ? 0x1 : 0x0) | 0x1) & 0x6f)
  t641 = zext<?>(v3821)
  t642 = extract<63:56>(v3848)
  t643 = extract<55:48>(v3848)
  t644 = extract<47:40>(v3848)
  t645 = extract<39:32>(v3848)
  t646 = extract<31:24>(v3848)
  t647 = extract<23:16>(v3848)
  t648 = extract<15:8>(v3848)
  t649 = extract<63:56>(v4111)
  t650 = extract<55:48>(v4111)
  t651 = extract<47:40>(v4111)
  t652 = extract<39:32>(v4111)
  t653 = extract<31:24>(v4111)
  t654 = extract<23:16>(v4111)
  t655 = extract<15:8>(v4111)
  t656 = extract<63:56>(v4124)
  t657 = extract<55:48>(v4124)
  t658 = extract<47:40>(v4124)
  t659 = extract<39:32>(v4124)
  t660 = extract<31:24>(v4124)
  t661 = extract<23:16>(v4124)
  t662 = extract<15:8>(v4124)
  t663 = extract<63:56>(v4137)
  t664 = extract<55:48>(v4137)
  t665 = extract<47:40>(v4137)
  t666 = extract<39:32>(v4137)
  t667 = extract<31:24>(v4137)
  t668 = extract<23:16>(v4137)
  t669 = extract<15:8>(v4137)
  t670 = extract<63:56>(v4150)
  t671 = extract<55:48>(v4150)
  t672 = extract<47:40>(v4150)
  t673 = extract<39:32>(v4150)
  t674 = extract<31:24>(v4150)
  t675 = extract<23:16>(v4150)
  t676 = extract<15:8>(v4150)
  t677 = extract<63:56>(v4163)
  t678 = extract<55:48>(v4163)
  t679 = extract<47:40>(v4163)
  t680 = extract<39:32>(v4163)
  t681 = extract<31:24>(v4163)
  t682 = extract<23:16>(v4163)
  t683 = extract<15:8>(v4163)
  t684 = extract<63:56>(v4193)
  t685 = extract<55:48>(v4193)
  t686 = extract<47:40>(v4193)
  t687 = extract<39:32>(v4193)
  t688 = extract<31:24>(v4193)
  t689 = extract<23:16>(v4193)
  t690 = extract<15:8>(v4193)
  t691 = extract<63:56>(v4382)
  t692 = extract<55:48>(v4382)
  t693 = extract<47:40>(v4382)
  t694 = extract<39:32>(v4382)
  t695 = extract<31:24>(v4382)
  t696 = extract<23:16>(v4382)
  t697 = extract<15:8>(v4382)
  t698 = (v4713 - v4720)
  t699 = (extract<31:0>(v4737) & extract<31:0>(v4660))
  t700 = extract<63:56>(v4935)
  t701 = extract<55:48>(v4935)
  t702 = extract<47:40>(v4935)
  t703 = extract<39:32>(v4935)
  t704 = extract<31:24>(v4935)
  t705 = extract<23:16>(v4935)
  t706 = extract<15:8>(v4935)
  t707 = extract<63:56>(v5144)
  t708 = extract<55:48>(v5144)
  t709 = extract<47:40>(v5144)
  t710 = extract<39:32>(v5144)
  t711 = extract<31:24>(v5144)
  t712 = extract<23:16>(v5144)
  t713 = extract<15:8>(v5144)
  t714 = extract<63:56>(v5349)
  t715 = extract<55:48>(v5349)
  t716 = extract<47:40>(v5349)
  t717 = extract<39:32>(v5349)
  t718 = extract<31:24>(v5349)
  t719 = extract<23:16>(v5349)
  t720 = extract<15:8>(v5349)
  t721 = extract<63:56>(v5236)
  t722 = extract<55:48>(v5236)
  t723 = extract<47:40>(v5236)
  t724 = extract<39:32>(v5236)
  t725 = extract<31:24>(v5236)
  t726 = extract<23:16>(v5236)
  t727 = extract<15:8>(v5236)
  t728 = extract<63:56>(v5531)
  t729 = extract<55:48>(v5531)
  t730 = extract<47:40>(v5531)
  t731 = extract<39:32>(v5531)
  t732 = extract<31:24>(v5531)
  t733 = extract<23:16>(v5531)
  t734 = extract<15:8>(v5531)
  t735 = extract<63:56>(v5564)
  t736 = extract<55:48>(v5564)
  t737 = extract<47:40>(v5564)
  t738 = extract<39:32>(v5564)
  t739 = extract<31:24>(v5564)
  t740 = extract<23:16>(v5564)
  t741 = extract<15:8>(v5564)
  t742 = extract<63:56>(v5651)
  t743 = extract<55:48>(v5651)
  t744 = extract<47:40>(v5651)
  t745 = extract<39:32>(v5651)
  t746 = extract<31:24>(v5651)
  t747 = extract<23:16>(v5651)
  t748 = extract<15:8>(v5651)
  t749 = (0x82632cf1 * extract<31:0>(v4382))
  t750 = extract<63:56>(v5787)
  t751 = extract<55:48>(v5787)
  t752 = extract<47:40>(v5787)
  t753 = extract<39:32>(v5787)
  t754 = extract<31:24>(v5787)
  t755 = extract<23:16>(v5787)
  t756 = extract<15:8>(v5787)
  t757 = extract<63:56>(v5899)
  t758 = extract<55:48>(v5899)
  t759 = extract<47:40>(v5899)
  t760 = extract<39:32>(v5899)
  t761 = extract<31:24>(v5899)
  t762 = extract<23:16>(v5899)
  t763 = extract<15:8>(v5899)
  t764 = (v6087 - 0xf)
  t765 = extract<63:56>(v6081)
  t766 = extract<55:48>(v6081)
  t767 = extract<47:40>(v6081)
  t768 = extract<39:32>(v6081)
  t769 = extract<31:24>(v6081)
  t770 = extract<23:16>(v6081)
  t771 = extract<15:8>(v6081)
  t772 = extract<63:56>(v6087)
  t773 = extract<55:48>(v6087)
  t774 = extract<47:40>(v6087)
  t775 = extract<39:32>(v6087)
  t776 = extract<31:24>(v6087)
  t777 = extract<23:16>(v6087)
  t778 = extract<15:8>(v6087)
  t779 = extract<63:56>(v6185)
  t780 = extract<55:48>(v6185)
  t781 = extract<47:40>(v6185)
  t782 = extract<39:32>(v6185)
  t783 = extract<31:24>(v6185)
  t784 = extract<23:16>(v6185)
  t785 = extract<15:8>(v6185)
  t786 = extract<63:56>(v6103)
  t787 = extract<55:48>(v6103)
  t788 = extract<47:40>(v6103)
  t789 = extract<39:32>(v6103)
  t790 = extract<31:24>(v6103)
  t791 = extract<23:16>(v6103)
  t792 = extract<15:8>(v6103)
  t793 = extract<63:56>(v6107)
  t794 = extract<55:48>(v6107)
  t795 = extract<47:40>(v6107)
  t796 = extract<39:32>(v6107)
  t797 = extract<31:24>(v6107)
  t798 = extract<23:16>(v6107)
  t799 = extract<15:8>(v6107)
  t800 = extract<63:56>(v6123)
  t801 = extract<55:48>(v6123)
  t802 = extract<47:40>(v6123)
  t803 = extract<39:32>(v6123)
  t804 = extract<31:24>(v6123)
  t805 = extract<23:16>(v6123)
  t806 = extract<15:8>(v6123)
  t807 = extract<63:56>(v6127)
  t808 = extract<55:48>(v6127)
  t809 = extract<47:40>(v6127)
  t810 = extract<39:32>(v6127)
  t811 = extract<31:24>(v6127)
  t812 = extract<23:16>(v6127)
  t813 = extract<15:8>(v6127)
  t814 = extract<63:56>(v6137)
  t815 = extract<55:48>(v6137)
  t816 = extract<47:40>(v6137)
  t817 = extract<39:32>(v6137)
  t818 = extract<31:24>(v6137)
  t819 = extract<23:16>(v6137)
  t820 = extract<15:8>(v6137)
  t821 = extract<63:56>(v7056)
  t822 = extract<55:48>(v7056)
  t823 = extract<47:40>(v7056)
  t824 = extract<39:32>(v7056)
  t825 = extract<31:24>(v7056)
  t826 = extract<23:16>(v7056)
  t827 = extract<15:8>(v7056)
  t828 = extract<63:56>(v7176)
  t829 = extract<55:48>(v7176)
  t830 = extract<47:40>(v7176)
  t831 = extract<39:32>(v7176)
  t832 = extract<31:24>(v7176)
  t833 = extract<23:16>(v7176)
  t834 = extract<15:8>(v7176)
  t835 = extract<63:56>(v7214)
  t836 = extract<55:48>(v7214)
  t837 = extract<47:40>(v7214)
  t838 = extract<39:32>(v7214)
  t839 = extract<31:24>(v7214)
  t840 = extract<23:16>(v7214)
  t841 = extract<15:8>(v7214)
  t842 = ((v7379 == 1) ? 0x1 : 0x0)
  t843 = ((v7392 == 1) ? 0x1 : 0x0)
  t844 = ((v7405 == 1) ? 0x1 : 0x0)
  t845 = extract<63:56>(v7411)
  t846 = extract<55:48>(v7411)
  t847 = extract<47:40>(v7411)
  t848 = extract<39:32>(v7411)
  t849 = extract<31:24>(v7411)
  t850 = extract<23:16>(v7411)
  t851 = extract<15:8>(v7411)
  t852 = extract<63:56>(v7500)
  t853 = extract<55:48>(v7500)
  t854 = extract<47:40>(v7500)
  t855 = extract<39:32>(v7500)
  t856 = extract<31:24>(v7500)
  t857 = extract<23:16>(v7500)
  t858 = extract<15:8>(v7500)
  t859 = (v7705 - v7712)
  t860 = ((((v7804 == 0) ? 0x1 : 0x0) | 0x1) & 0x93)
  t861 = zext<?>(v7822)
  t862 = extract<63:56>(v7857)
  t863 = extract<55:48>(v7857)
  t864 = extract<47:40>(v7857)
  t865 = extract<39:32>(v7857)
  t866 = extract<31:24>(v7857)
  t867 = extract<23:16>(v7857)
  t868 = extract<15:8>(v7857)
  t869 = (v8110 - v8101)
  t870 = (extract<31:0>(v8137) + zext<?>(v8146))
  t871 = extract<63:56>(v9501)
  t872 = extract<55:48>(v9501)
  t873 = extract<47:40>(v9501)
  t874 = extract<39:32>(v9501)
  t875 = extract<31:24>(v9501)
  t876 = extract<23:16>(v9501)
  t877 = extract<15:8>(v9501)
  t878 = extract<63:56>(v9769)
  t879 = extract<55:48>(v9769)
  t880 = extract<47:40>(v9769)
  t881 = extract<39:32>(v9769)
  t882 = extract<31:24>(v9769)
  t883 = extract<23:16>(v9769)
  t884 = extract<15:8>(v9769)
  t885 = extract<63:56>(v9782)
  t886 = extract<55:48>(v9782)
  t887 = extract<47:40>(v9782)
  t888 = extract<39:32>(v9782)
  t889 = extract<31:24>(v9782)
  t890 = extract<23:16>(v9782)
  t891 = extract<15:8>(v9782)
  t892 = extract<63:56>(v9821)
  t893 = extract<55:48>(v9821)
  t894 = extract<47:40>(v9821)
  t895 = extract<39:32>(v9821)
  t896 = extract<31:24>(v9821)
  t897 = extract<23:16>(v9821)
  t898 = extract<15:8>(v9821)
  t899 = extract<63:56>(v9834)
  t900 = extract<55:48>(v9834)
  t901 = extract<47:40>(v9834)
  t902 = extract<39:32>(v9834)
  t903 = extract<31:24>(v9834)
  t904 = extract<23:16>(v9834)
  t905 = extract<15:8>(v9834)
  t906 = (v9935 - v9942)
  t907 = (extract<31:0>(v10091) & extract<31:0>(v9695))
  t908 = extract<63:56>(v10532)
  t909 = extract<55:48>(v10532)
  t910 = extract<47:40>(v10532)
  t911 = extract<39:32>(v10532)
  t912 = extract<31:24>(v10532)
  t913 = extract<23:16>(v10532)
  t914 = extract<15:8>(v10532)
  t915 = extract<63:56>(v10622)
  t916 = extract<55:48>(v10622)
  t917 = extract<47:40>(v10622)
  t918 = extract<39:32>(v10622)
  t919 = extract<31:24>(v10622)
  t920 = extract<23:16>(v10622)
  t921 = extract<15:8>(v10622)
  t922 = ((((v7392 == 1) ? 0x1 : 0x0) & ((v7405 == 1) ? 0x1 : 0x0)) & ((v7379 == 1) ? 0x1 : 0x0))
  t923 = zext<?>(v10794)
  t924 = extract<63:56>(v10945)
  t925 = extract<55:48>(v10945)
  t926 = extract<47:40>(v10945)
  t927 = extract<39:32>(v10945)
  t928 = extract<31:24>(v10945)
  t929 = extract<23:16>(v10945)
  t930 = extract<15:8>(v10945)
  t931 = extract<63:56>(v10953)
  t932 = extract<55:48>(v10953)
  t933 = extract<47:40>(v10953)
  t934 = extract<39:32>(v10953)
  t935 = extract<31:24>(v10953)
  t936 = extract<23:16>(v10953)
  t937 = extract<15:8>(v10953)
  t938 = extract<63:56>(v11078)
  t939 = extract<55:48>(v11078)
  t940 = extract<47:40>(v11078)
  t941 = extract<39:32>(v11078)
  t942 = extract<31:24>(v11078)
  t943 = extract<23:16>(v11078)
  t944 = extract<15:8>(v11078)
  t945 = extract<63:56>(v11110)
  t946 = extract<55:48>(v11110)
  t947 = extract<47:40>(v11110)
  t948 = extract<39:32>(v11110)
  t949 = extract<31:24>(v11110)
  t950 = extract<23:16>(v11110)
  t951 = extract<15:8>(v11110)
  t952 = extract<63:56>(v11154)
  t953 = extract<55:48>(v11154)
  t954 = extract<47:40>(v11154)
  t955 = extract<39:32>(v11154)
  t956 = extract<31:24>(v11154)
  t957 = extract<23:16>(v11154)
  t958 = extract<15:8>(v11154)
  t959 = extract<63:56>(v11414)
  t960 = extract<55:48>(v11414)
  t961 = extract<47:40>(v11414)
  t962 = extract<39:32>(v11414)
  t963 = extract<31:24>(v11414)
  t964 = extract<23:16>(v11414)
  t965 = extract<15:8>(v11414)
  t966 = extract<63:56>(v11449)
  t967 = extract<55:48>(v11449)
  t968 = extract<47:40>(v11449)
  t969 = extract<39:32>(v11449)
  t970 = extract<31:24>(v11449)
  t971 = extract<23:16>(v11449)
  t972 = extract<15:8>(v11449)
  t973 = extract<63:56>(v11484)
  t974 = extract<55:48>(v11484)
  t975 = extract<47:40>(v11484)
  t976 = extract<39:32>(v11484)
  t977 = extract<31:24>(v11484)
  t978 = extract<23:16>(v11484)
  t979 = extract<15:8>(v11484)
  t980 = extract<63:56>(v11784)
  t981 = extract<55:48>(v11784)
  t982 = extract<47:40>(v11784)
  t983 = extract<39:32>(v11784)
  t984 = extract<31:24>(v11784)
  t985 = extract<23:16>(v11784)
  t986 = extract<15:8>(v11784)
  t987 = ((((v7392 == 1) ? 0x1 : 0x0) & ((v7379 == 1) ? 0x1 : 0x0)) & ((v7405 == 1) ? 0x1 : 0x0))
  t988 = zext<?>(v11837)
  t989 = extract<63:56>(v11999)
  t990 = extract<55:48>(v11999)
  t991 = extract<47:40>(v11999)
  t992 = extract<39:32>(v11999)
  t993 = extract<31:24>(v11999)
  t994 = extract<23:16>(v11999)
  t995 = extract<15:8>(v11999)
  t996 = extract<63:56>(v12028)
  t997 = extract<55:48>(v12028)
  t998 = extract<47:40>(v12028)
  t999 = extract<39:32>(v12028)
  t1000 = extract<31:24>(v12028)
  t1001 = extract<23:16>(v12028)
  t1002 = extract<15:8>(v12028)
  t1003 = extract<63:56>(v12272)
  t1004 = extract<55:48>(v12272)
  t1005 = extract<47:40>(v12272)
  t1006 = extract<39:32>(v12272)
  t1007 = extract<31:24>(v12272)
  t1008 = extract<23:16>(v12272)
  t1009 = extract<15:8>(v12272)
  t1010 = extract<63:56>(v12429)
  t1011 = extract<55:48>(v12429)
  t1012 = extract<47:40>(v12429)
  t1013 = extract<39:32>(v12429)
  t1014 = extract<31:24>(v12429)
  t1015 = extract<23:16>(v12429)
  t1016 = extract<15:8>(v12429)
  t1017 = extract<63:56>(v12469)
  t1018 = extract<55:48>(v12469)
  t1019 = extract<47:40>(v12469)
  t1020 = extract<39:32>(v12469)
  t1021 = extract<31:24>(v12469)
  t1022 = extract<23:16>(v12469)
  t1023 = extract<15:8>(v12469)
  t1024 = extract<31:0>(v12619)
  t1025 = extract<63:56>(v12652)
  t1026 = extract<55:48>(v12652)
  t1027 = extract<47:40>(v12652)
  t1028 = extract<39:32>(v12652)
  t1029 = extract<31:24>(v12652)
  t1030 = extract<23:16>(v12652)
  t1031 = extract<15:8>(v12652)
  t1032 = extract<63:56>(v12797)
  t1033 = extract<55:48>(v12797)
  t1034 = extract<47:40>(v12797)
  t1035 = extract<39:32>(v12797)
  t1036 = extract<31:24>(v12797)
  t1037 = extract<23:16>(v12797)
  t1038 = extract<15:8>(v12797)
  t1039 = extract<63:56>(v12739)
  t1040 = extract<55:48>(v12739)
  t1041 = extract<47:40>(v12739)
  t1042 = extract<39:32>(v12739)
  t1043 = extract<31:24>(v12739)
  t1044 = extract<23:16>(v12739)
  t1045 = extract<15:8>(v12739)
  t1046 = extract<63:56>(v12731)
  t1047 = extract<55:48>(v12731)
  t1048 = extract<47:40>(v12731)
  t1049 = extract<39:32>(v12731)
  t1050 = extract<31:24>(v12731)
  t1051 = extract<23:16>(v12731)
  t1052 = extract<15:8>(v12731)
  t1053 = extract<63:56>(v12941)
  t1054 = extract<55:48>(v12941)
  t1055 = extract<47:40>(v12941)
  t1056 = extract<39:32>(v12941)
  t1057 = extract<31:24>(v12941)
  t1058 = extract<23:16>(v12941)
  t1059 = extract<15:8>(v12941)
  t1060 = extract<63:56>(v13019)
  t1061 = extract<55:48>(v13019)
  t1062 = extract<47:40>(v13019)
  t1063 = extract<39:32>(v13019)
  t1064 = extract<31:24>(v13019)
  t1065 = extract<23:16>(v13019)
  t1066 = extract<15:8>(v13019)
  t1067 = (((v13467 == 0) ? 0x1 : 0x0) & 0x92)
  t1068 = zext<?>(v13485)
  t1069 = extract<63:56>(v13762)
  t1070 = extract<55:48>(v13762)
  t1071 = extract<47:40>(v13762)
  t1072 = extract<39:32>(v13762)
  t1073 = extract<31:24>(v13762)
  t1074 = extract<23:16>(v13762)
  t1075 = extract<15:8>(v13762)
  t1076 = extract<63:56>(v13775)
  t1077 = extract<55:48>(v13775)
  t1078 = extract<47:40>(v13775)
  t1079 = extract<39:32>(v13775)
  t1080 = extract<31:24>(v13775)
  t1081 = extract<23:16>(v13775)
  t1082 = extract<15:8>(v13775)
  t1083 = extract<63:56>(v13788)
  t1084 = extract<55:48>(v13788)
  t1085 = extract<47:40>(v13788)
  t1086 = extract<39:32>(v13788)
  t1087 = extract<31:24>(v13788)
  t1088 = extract<23:16>(v13788)
  t1089 = extract<15:8>(v13788)
  t1090 = extract<63:56>(v13801)
  t1091 = extract<55:48>(v13801)
  t1092 = extract<47:40>(v13801)
  t1093 = extract<39:32>(v13801)
  t1094 = extract<31:24>(v13801)
  t1095 = extract<23:16>(v13801)
  t1096 = extract<15:8>(v13801)
  t1097 = extract<63:56>(v13857)
  t1098 = extract<55:48>(v13857)
  t1099 = extract<47:40>(v13857)
  t1100 = extract<39:32>(v13857)
  t1101 = extract<31:24>(v13857)
  t1102 = extract<23:16>(v13857)
  t1103 = extract<15:8>(v13857)
  t1104 = extract<63:56>(v14046)
  t1105 = extract<55:48>(v14046)
  t1106 = extract<47:40>(v14046)
  t1107 = extract<39:32>(v14046)
  t1108 = extract<31:24>(v14046)
  t1109 = extract<23:16>(v14046)
  t1110 = extract<15:8>(v14046)
  t1111 = (v14377 - v14384)
  t1112 = (extract<31:0>(v14401) & extract<31:0>(v14324))
  t1113 = (extract<31:0>(v14568) & 0x1)
  t1114 = extract<63:56>(v14571)
  t1115 = extract<55:48>(v14571)
  t1116 = extract<47:40>(v14571)
  t1117 = extract<39:32>(v14571)
  t1118 = extract<31:24>(v14570)
  t1119 = extract<23:16>(v14570)
  t1120 = extract<15:8>(v14570)
  t1121 = extract<63:56>(v14600)
  t1122 = extract<55:48>(v14600)
  t1123 = extract<47:40>(v14600)
  t1124 = extract<39:32>(v14600)
  t1125 = extract<31:24>(v14600)
  t1126 = extract<23:16>(v14600)
  t1127 = extract<15:8>(v14600)
  t1128 = extract<63:56>(v14809)
  t1129 = extract<55:48>(v14809)
  t1130 = extract<47:40>(v14809)
  t1131 = extract<39:32>(v14809)
  t1132 = extract<31:24>(v14809)
  t1133 = extract<23:16>(v14809)
  t1134 = extract<15:8>(v14809)
  t1135 = extract<63:56>(v15014)
  t1136 = extract<55:48>(v15014)
  t1137 = extract<47:40>(v15014)
  t1138 = extract<39:32>(v15014)
  t1139 = extract<31:24>(v15014)
  t1140 = extract<23:16>(v15014)
  t1141 = extract<15:8>(v15014)
  t1142 = extract<63:56>(v15103)
  t1143 = extract<55:48>(v15103)
  t1144 = extract<47:40>(v15103)
  t1145 = extract<39:32>(v15103)
  t1146 = extract<31:24>(v15103)
  t1147 = extract<23:16>(v15103)
  t1148 = extract<15:8>(v15103)
  t1149 = extract<63:56>(v14901)
  t1150 = extract<55:48>(v14901)
  t1151 = extract<47:40>(v14901)
  t1152 = extract<39:32>(v14901)
  t1153 = extract<31:24>(v14901)
  t1154 = extract<23:16>(v14901)
  t1155 = extract<15:8>(v14901)
  t1156 = extract<63:56>(v15316)
  t1157 = extract<55:48>(v15316)
  t1158 = extract<47:40>(v15316)
  t1159 = extract<39:32>(v15316)
  t1160 = extract<31:24>(v15316)
  t1161 = extract<23:16>(v15316)
  t1162 = extract<15:8>(v15316)
  t1163 = (0xfaf60abd * extract<31:0>(v14046))
  t1164 = extract<63:56>(v15452)
  t1165 = extract<55:48>(v15452)
  t1166 = extract<47:40>(v15452)
  t1167 = extract<39:32>(v15452)
  t1168 = extract<31:24>(v15452)
  t1169 = extract<23:16>(v15452)
  t1170 = extract<15:8>(v15452)
  t1171 = extract<63:56>(v15564)
  t1172 = extract<55:48>(v15564)
  t1173 = extract<47:40>(v15564)
  t1174 = extract<39:32>(v15564)
  t1175 = extract<31:24>(v15564)
  t1176 = extract<23:16>(v15564)
  t1177 = extract<15:8>(v15564)
  t1178 = extract<63:56>(v15609)
  t1179 = extract<55:48>(v15609)
  t1180 = extract<47:40>(v15609)
  t1181 = extract<39:32>(v15609)
  t1182 = extract<31:24>(v15609)
  t1183 = extract<23:16>(v15609)
  t1184 = extract<15:8>(v15609)
  t1185 = extract<63:56>(v15788)
  t1186 = extract<55:48>(v15788)
  t1187 = extract<47:40>(v15788)
  t1188 = extract<39:32>(v15788)
  t1189 = extract<31:24>(v15788)
  t1190 = extract<23:16>(v15788)
  t1191 = extract<15:8>(v15788)
  t1192 = extract<63:56>(v15746)
  t1193 = extract<55:48>(v15746)
  t1194 = extract<47:40>(v15746)
  t1195 = extract<39:32>(v15746)
  t1196 = extract<31:24>(v15746)
  t1197 = extract<23:16>(v15746)
  t1198 = extract<15:8>(v15746)
  t1199 = (v15938 & v15923)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18016fab7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811ad714: mov rbp, rsp
    rbp = v2770;

    // 0x1811ad71e: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1811ad72d: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x1811ad735: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1811ad773: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1811ad796: add rdx, rax
    rdx = v2864;

    // 0x1811ad7a7: mov rcx, rdi
    rcx = v2805;

    // 0x1811ad7aa: and rcx, rax
    rcx = t1;

    // 0x1811ad7ad: lea rsi, [r11 + rdi]
    rsi = v2805;

    // 0x1811ad7b8: and rsi, rax
    rsi = t2;

    // 0x1811ad7bb: mov rax, r11
    rax = v2862;

    // 0x1811ad7c2: shr rdi, 0x26
    rdi = t3;

    // 0x1811ad7c9: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1811ad7ce: adc edi, eax
    rdi = t4;

    // 0x1811ad7d0: shl rdi, 0x26
    rdi = t5;

    // 0x1811ad7d4: or rdi, rsi
    rdi = t6;

    // 0x1811ad7e8: seta r14b
    r14 = t7;

    // 0x1811ad7f6: mov rdi, rcx
    rdi = v2970;

    // 0x1811ad7f9: mov rsi, rcx
    rsi = v2970;

    // 0x1811ad7fc: xor rsi, rax
    rsi = t8;

    // 0x1811ad7ff: imul rsi, rax
    rsi = t9;

    // 0x1811ad803: mov rcx, rsi
    rcx = v3031;

    // 0x1811ad806: shr rcx, 0x3c
    rcx = t10;

    // 0x1811ad80a: mov r8, rsi
    r8 = v3031;

    // 0x1811ad80d: shr r8, 0x20
    r8 = t11;

    // 0x1811ad811: shr r8, cl
    r8 = t12;

    // 0x1811ad814: xor r8, rsi
    r8 = t13;

    // 0x1811ad817: imul r8, rax
    r8 = t14;

    // 0x1811ad825: mov rsi, rdi
    rsi = v3020;

    // 0x1811ad828: mov r10, rdi
    r10 = v3020;

    // 0x1811ad82b: xor rsi, rax
    rsi = t15;

    // 0x1811ad82e: imul rsi, rax
    rsi = t16;

    // 0x1811ad832: mov rcx, rsi
    rcx = v3084;

    // 0x1811ad835: shr rcx, 0x3c
    rcx = t17;

    // 0x1811ad839: mov rdi, rsi
    rdi = v3084;

    // 0x1811ad83c: shr rdi, 0x20
    rdi = t18;

    // 0x1811ad840: shr rdi, cl
    rdi = t19;

    // 0x1811ad843: xor rdi, rsi
    rdi = t20;

    // 0x1811ad846: imul rdi, rax
    rdi = t21;

    // 0x1811ad84a: xor rdi, r8
    rdi = t22;

    // 0x1811ad857: xor rax, rdi
    rax = t23;

    // 0x1811ad868: mov rdi, r10
    rdi = v3075;

    // 0x1811ad86b: mov rbx, r10
    rbx = v3075;

    // 0x1811ad872: xor rdi, rax
    rdi = t24;

    // 0x1811ad875: imul rdi, rax
    rdi = t25;

    // 0x1811ad879: mov rcx, rdi
    rcx = v3175;

    // 0x1811ad87c: shr rcx, 0x3c
    rcx = t26;

    // 0x1811ad880: mov rsi, rdi
    rsi = v3175;

    // 0x1811ad883: shr rsi, 0x20
    rsi = t27;

    // 0x1811ad887: shr rsi, cl
    rsi = t28;

    // 0x1811ad88a: xor rsi, rdi
    rsi = t29;

    // 0x1811ad88d: imul rsi, rax
    rsi = t30;

    // 0x1811ad891: mov r10, r8
    r10 = v3067;

    // 0x1811ad898: xor rsi, r8
    rsi = t31;

    // 0x1811ad8a5: mov r8, rbx
    r8 = v3155;

    // 0x1811ad8a8: xor r8, rdi
    r8 = t32;

    // 0x1811ad8ab: imul r8, rdi
    r8 = t33;

    // 0x1811ad8af: mov rcx, r8
    rcx = v3246;

    // 0x1811ad8b2: shr rcx, 0x3c
    rcx = t34;

    // 0x1811ad8b6: mov rax, r8
    rax = v3246;

    // 0x1811ad8b9: shr rax, 0x20
    rax = t35;

    // 0x1811ad8bd: shr rax, cl
    rax = t36;

    // 0x1811ad8ca: xor r13, rsi
    r13 = t37;

    // 0x1811ad8d1: xor rax, r8
    rax = t38;

    // 0x1811ad8d4: imul rax, rdi
    rax = t39;

    // 0x1811ad8d8: xor rax, r10
    rax = t40;

    // 0x1811ad8e5: mov rdi, r11
    rdi = v2862;

    // 0x1811ad8e8: xor rdi, rsi
    rdi = v3313;

    // 0x1811ad8ef: mov rcx, rdi
    rcx = v3324;

    // 0x1811ad8f6: mov r8, rdi
    r8 = v3324;

    // 0x1811ad90a: xor r15, rax
    r15 = t41;

    // 0x1811ad922: mov rdi, r11
    rdi = v2862;

    // 0x1811ad925: xor rdi, rsi
    rdi = v3384;

    // 0x1811ad92c: mov rcx, rdi
    rcx = v3395;

    // 0x1811ad933: mov rax, rdi
    rax = v3395;

    // 0x1811ad947: mov r10, r8
    r10 = v3380;

    // 0x1811ad954: mov rdi, r11
    rdi = v2862;

    // 0x1811ad95b: xor rdi, rsi
    rdi = v3444;

    // 0x1811ad962: mov rcx, rdi
    rcx = v3466;

    // 0x1811ad969: mov r8, rdi
    r8 = v3466;

    // 0x1811ad9ae: sete bl
    rbx = t42;

    // 0x1811ad9bb: xor r11, rsi
    r11 = v3580;

    // 0x1811ad9c2: mov rcx, r11
    rcx = v3589;

    // 0x1811ad9c9: mov r8, r11
    r8 = v3589;

    // 0x1811ad9da: and bl, r14b
    rbx = t42;

    // 0x1811ada09: mov rax, rsi
    rax = v3659;

    // 0x1811ada0c: or rax, rcx
    rax = v3677;

    // 0x1811ada0f: mov rcx, rax
    rcx = v3692;

    // 0x1811ada41: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1811ada49: add rax, rsi
    rax = v3753;

    // 0x1811ada60: mov rax, qword ptr [rbp - 0x10]
    rax = v3133;

    // 0x1811ada64: or rax, r15
    rax = t43;

    // 0x1811ada67: or rax, r13
    rax = t44;

    // 0x1811ada6a: setne al
    rax = t45;

    // 0x1811ada6d: or al, dl
    rax = t46;

    // 0x1811ada6f: and al, r11b
    rax = t47;

    // 0x1811ada72: movzx eax, al
    rax = t48;

    // 0x1811ada75: or rax, rcx
    rax = v3823;

    // 0x1811ada82: imul rcx, rax
    rcx = t49;

    // 0x1811ada90: add rax, rcx
    rax = t50;

    // 0x1811ada93: imul rax, qword ptr [r12 + 0xb8]
    rax = t51;

    // 0x1811adaa3: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1811adabb: mov rcx, rdi
    rcx = v3863;

    // 0x1811adadd: mov r9, rdi
    r9 = v3863;

    // 0x1811adb04: or r15, r8
    r15 = v3982;

    // 0x1811adb15: imul r13, r8
    r13 = v4005;

    // 0x1811adb49: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1811adb51: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1811adb5d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1811adb69: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1811adb78: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1811adb87: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1811adb96: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x1811adbb7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2988;

    // 0x1811adbbb: mov r11, qword ptr [rbp - 0x28]
    r11 = v2896;

    // 0x1811adbd7: or r14, rax
    r14 = v4219;

    // 0x1811adbe8: mov r11, rdx
    r11 = v4244;

    // 0x1811adbee: imul r11, r8
    r11 = v4248;

    // 0x1811adbfb: mov rax, rcx
    rax = v4277;

    // 0x1811adc26: or rsi, rax
    rsi = v4334;

    // 0x1811adc29: mov rax, rdx
    rax = v4244;

    // 0x1811adc2f: imul rax, r8
    rax = v4357;

    // 0x1811adc41: mov rdi, r10
    rdi = v4176;

    // 0x1811adc44: mov r9, r10
    r9 = v4176;

    // 0x1811adc47: xor r9, r8
    r9 = t52;

    // 0x1811adc4a: imul r9, r8
    r9 = t53;

    // 0x1811adc4e: mov rcx, r9
    rcx = v4393;

    // 0x1811adc51: shr rcx, 0x3c
    rcx = t54;

    // 0x1811adc55: mov rdx, r9
    rdx = v4393;

    // 0x1811adc58: shr rdx, 0x20
    rdx = t55;

    // 0x1811adc5c: shr rdx, cl
    rdx = t56;

    // 0x1811adc69: mov rax, rdi
    rax = v4382;

    // 0x1811adc6c: xor rax, r10
    rax = t57;

    // 0x1811adc6f: imul rax, r10
    rax = t58;

    // 0x1811adc73: mov rcx, rax
    rcx = v4433;

    // 0x1811adc76: shr rcx, 0x3c
    rcx = t59;

    // 0x1811adc7a: mov rbx, rax
    rbx = v4433;

    // 0x1811adc7d: shr rbx, 0x20
    rbx = t60;

    // 0x1811adc81: shr rbx, cl
    rbx = t61;

    // 0x1811adc84: xor rdx, r9
    rdx = t62;

    // 0x1811adc87: imul rdx, r8
    rdx = t63;

    // 0x1811adc8b: xor rbx, rax
    rbx = t64;

    // 0x1811adc8e: imul rbx, r10
    rbx = t65;

    // 0x1811adc92: xor rbx, rdx
    rbx = t66;

    // 0x1811adc9f: add r9, rbx
    r9 = t67;

    // 0x1811adcac: mov r8, rdi
    r8 = v4382;

    // 0x1811adcaf: xor r8, rax
    r8 = t68;

    // 0x1811adcb2: imul r8, rax
    r8 = t69;

    // 0x1811adcb6: mov rcx, r8
    rcx = v4512;

    // 0x1811adcb9: shr rcx, 0x3c
    rcx = t70;

    // 0x1811adcbd: mov r10, r8
    r10 = v4512;

    // 0x1811adcc0: shr r10, 0x20
    r10 = t71;

    // 0x1811adcc4: shr r10, cl
    r10 = t72;

    // 0x1811adcc7: xor r10, r8
    r10 = t73;

    // 0x1811adcca: imul r10, rax
    r10 = t74;

    // 0x1811adcce: xor r10, rdx
    r10 = t75;

    // 0x1811adcdb: xor rax, r10
    rax = t76;

    // 0x1811adce8: mov r10, rdi
    r10 = v4382;

    // 0x1811adcf2: xor r10, r8
    r10 = t77;

    // 0x1811adcf5: imul r10, r8
    r10 = t78;

    // 0x1811adcf9: mov rcx, r10
    rcx = v4590;

    // 0x1811adcfc: shr rcx, 0x3c
    rcx = t79;

    // 0x1811add00: mov rbx, r10
    rbx = v4590;

    // 0x1811add03: shr rbx, 0x20
    rbx = t80;

    // 0x1811add07: shr rbx, cl
    rbx = t81;

    // 0x1811add0a: xor rbx, r10
    rbx = t82;

    // 0x1811add0d: imul rbx, r8
    rbx = t83;

    // 0x1811add11: xor rbx, rdx
    rbx = t84;

    // 0x1811add1e: xor rcx, rbx
    rcx = t85;

    // 0x1811add23: or rcx, rax
    rcx = t86;

    // 0x1811add26: sete bl
    rbx = t87;

    // 0x1811add33: mov r8, rdi
    r8 = v4382;

    // 0x1811add36: xor r8, rax
    r8 = t88;

    // 0x1811add39: imul r8, rax
    r8 = t89;

    // 0x1811add3d: mov rcx, r8
    rcx = v4673;

    // 0x1811add40: shr rcx, 0x3c
    rcx = t90;

    // 0x1811add44: mov r10, r8
    r10 = v4673;

    // 0x1811add47: shr r10, 0x20
    r10 = t91;

    // 0x1811add4b: shr r10, cl
    r10 = t92;

    // 0x1811add4e: xor r10, r8
    r10 = t93;

    // 0x1811add51: imul r10, rax
    r10 = t94;

    // 0x1811add55: xor r10, rdx
    r10 = t95;

    // 0x1811add67: sete al
    rax = t96;

    // 0x1811add6a: and eax, ebx
    rax = t97;

    // 0x1811add6c: imul rax, r9
    rax = t98;

    // 0x1811add70: mov r8, qword ptr [rbp - 0x80]
    r8 = v3277;

    // 0x1811add74: or r8, qword ptr [rbp - 0x10]
    r8 = t99;

    // 0x1811add7c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2807;

    // 0x1811add82: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2849;

    // 0x1811add92: sub r9, rax
    r9 = t100;

    // 0x1811add95: add r9, 0x2e29e
    r9 = t101;

    // 0x1811adda0: mov rbx, rdx
    rbx = v4777;

    // 0x1811adda5: or r8, qword ptr [rbp - 0x20]
    r8 = t102;

    // 0x1811addba: sete dl
    rdx = t103;

    // 0x1811addbd: mov r8, rdx
    r8 = v4848;

    // 0x1811addc0: mov r10, qword ptr [rbp - 0x88]
    r10 = v3734;

    // 0x1811addc7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4365;

    // 0x1811addd9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3075;

    // 0x1811adddd: xor rsi, rdx
    rsi = t104;

    // 0x1811adde0: imul rsi, rdx
    rsi = t105;

    // 0x1811adde4: mov rcx, rsi
    rcx = v4875;

    // 0x1811adde7: shr rcx, 0x3c
    rcx = t106;

    // 0x1811addeb: mov r14, rsi
    r14 = v4875;

    // 0x1811addee: shr r14, 0x20
    r14 = t107;

    // 0x1811addf2: shr r14, cl
    r14 = t108;

    // 0x1811addf5: mov r11, r8
    r11 = v4850;

    // 0x1811addff: xor r14, rsi
    r14 = t109;

    // 0x1811ade02: imul r14, rdx
    r14 = t110;

    // 0x1811ade06: xor r14, qword ptr [rbp - 0x38]
    r14 = t111;

    // 0x1811ade0e: add r9, rax
    r9 = v4747;

    // 0x1811ade11: mov rax, r14
    rax = v4935;

    // 0x1811ade14: sub rax, r9
    rax = t112;

    // 0x1811ade21: mov r8, qword ptr [rbp - 0x60]
    r8 = v2862;

    // 0x1811ade25: xor r8, rdi
    r8 = v4971;

    // 0x1811ade2c: mov rcx, r8
    rcx = v4982;

    // 0x1811ade33: mov rdx, r8
    rdx = v4982;

    // 0x1811ade47: add rsi, rax
    rsi = t113;

    // 0x1811ade4e: lea rax, [r9 + rsi]
    rax = v4953;

    // 0x1811ade5c: sub rcx, rax
    rcx = t114;

    // 0x1811ade83: sub rdx, r9
    rdx = t115;

    // 0x1811ade86: sub rdx, rsi
    rdx = v5080;

    // 0x1811ade89: sub rdx, rcx
    rdx = v5088;

    // 0x1811ade96: add rsi, rdx
    rsi = t116;

    // 0x1811ade99: add rax, qword ptr [rbp - 0x18]
    rax = t117;

    // 0x1811ade9d: add rax, rcx
    rax = v5114;

    // 0x1811adeaa: add r12, rax
    r12 = t118;

    // 0x1811adeb2: add r12, rsi
    r12 = v5132;

    // 0x1811adeb9: mov r8, r10
    r8 = v4856;

    // 0x1811adec0: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3755;

    // 0x1811adec7: sub r15, r8
    r15 = v5169;

    // 0x1811adeca: add r8, qword ptr [rbp - 0xe8]
    r8 = v3714;

    // 0x1811adedb: mov r10, qword ptr [rbp - 0x50]
    r10 = v2807;

    // 0x1811adee2: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2792;

    // 0x1811adee9: mov rdx, rsi
    rdx = v5198;

    // 0x1811adeec: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4137;

    // 0x1811adef3: sub rsi, rdi
    rsi = t119;

    // 0x1811adef6: add rsi, rax
    rsi = t120;

    // 0x1811adf03: add rax, rsi
    rax = t121;

    // 0x1811adf06: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3692;

    // 0x1811adf11: add rax, rdi
    rax = v5202;

    // 0x1811adf14: mov rsi, rdi
    rsi = v5202;

    // 0x1811adf17: mov r13, qword ptr [rbp - 0xf8]
    r13 = v2805;

    // 0x1811adf1e: sub rsi, r13
    rsi = t122;

    // 0x1811adf25: mov r14, rbx
    r14 = v4806;

    // 0x1811adf28: add rsi, r13
    rsi = v5246;

    // 0x1811adf2b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4111;

    // 0x1811adf32: sub r9, rsi
    r9 = t123;

    // 0x1811adf35: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4906;

    // 0x1811adf50: sub rdi, rsi
    rdi = t124;

    // 0x1811adf53: add rsi, r9
    rsi = v5262;

    // 0x1811adf56: sub rdi, r9
    rdi = v5311;

    // 0x1811adf63: add r9, rdi
    r9 = t125;

    // 0x1811adf6a: add r9, rsi
    r9 = v5319;

    // 0x1811adf6d: mov r11, qword ptr [rbp - 0x28]
    r11 = v2673;

    // 0x1811adf78: mov r9, qword ptr [rbp - 0x60]
    r9 = v2862;

    // 0x1811adf7c: mov r10, qword ptr [rbp - 0x20]
    r10 = v4822;

    // 0x1811adf80: sub r10, r9
    r10 = v5383;

    // 0x1811adf87: mov r12, r14
    r12 = v5260;

    // 0x1811adf8a: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4124;

    // 0x1811adf91: sub rdi, r9
    rdi = v5399;

    // 0x1811adf94: sub rdi, r10
    rdi = v5401;

    // 0x1811adf97: add r10, r9
    r10 = v5381;

    // 0x1811adf9a: mov rsi, rcx
    rsi = v5230;

    // 0x1811adf9d: or rsi, rbx
    rsi = v5280;

    // 0x1811adfa4: add rdi, r10
    rdi = v5417;

    // 0x1811adfaf: sub rdx, r15
    rdx = v5303;

    // 0x1811adfbf: add r8, r15
    r8 = v5179;

    // 0x1811adfd3: add rdx, rdi
    rdx = v5497;

    // 0x1811adfe4: mov rax, qword ptr [rbp - 0xf0]
    rax = v3848;

    // 0x1811adff2: mov r10, r11
    r10 = v5357;

    // 0x1811adff5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4163;

    // 0x1811adffc: mov rax, rdx
    rax = v5546;

    // 0x1811adfff: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4150;

    // 0x1811ae006: sub rax, rdi
    rax = t126;

    // 0x1811ae00d: add rax, rdi
    rax = v5550;

    // 0x1811ae01e: sub rdx, r9
    rdx = v5546;

    // 0x1811ae021: or rax, rsi
    rax = v5585;

    // 0x1811ae024: or rsi, r14
    rsi = v5260;

    // 0x1811ae02b: add rsi, r9
    rsi = v5381;

    // 0x1811ae035: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4835;

    // 0x1811ae039: sub r13, rdx
    r13 = v5246;

    // 0x1811ae03c: imul rax, r13
    rax = v5639;

    // 0x1811ae040: add rax, rdx
    rax = v5647;

    // 0x1811ae04a: mov r11, qword ptr [rbp - 0x58]
    r11 = v2988;

    // 0x1811ae04e: sub r9, r11
    r9 = t127;

    // 0x1811ae051: mov rax, rbx
    rax = v5280;

    // 0x1811ae054: or rax, r14
    rax = v5260;

    // 0x1811ae065: mov r9, qword ptr [rbp - 0x50]
    r9 = v2807;

    // 0x1811ae0a1: imul r9d, dword ptr [rbp - 0x98]
    r9 = t128;

    // 0x1811ae0a9: xor r9, rsi
    r9 = t129;

    // 0x1811ae0ac: sub r9, r11
    r9 = t130;

    // 0x1811ae0af: sub r9, rax
    r9 = v5759;

    // 0x1811ae0b6: add r9, rax
    r9 = v5689;

    // 0x1811ae0b9: add r9, r11
    r9 = v5670;

    // 0x1811ae0c3: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4178;

    // 0x1811ae0ca: sub rdx, r8
    rdx = v5716;

    // 0x1811ae0da: mov rsi, rcx
    rsi = v5230;

    // 0x1811ae0e1: add rax, r8
    rax = v5806;

    // 0x1811ae0eb: mov r8, qword ptr [rbp - 0x18]
    r8 = v4098;

    // 0x1811ae0ef: mov rax, qword ptr [rbp - 0x40]
    rax = v4935;

    // 0x1811ae0f3: add rax, r8
    rax = t131;

    // 0x1811ae0f6: sub rdi, rax
    rdi = t132;

    // 0x1811ae0f9: mov rcx, rax
    rcx = v5855;

    // 0x1811ae106: add rax, rdi
    rax = t133;

    // 0x1811ae113: add rdx, rcx
    rdx = t134;

    // 0x1811ae11a: mov rdi, rsi
    rdi = v5826;

    // 0x1811ae11d: add rdx, rax
    rdx = v5885;

    // 0x1811ae127: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5061;

    // 0x1811ae130: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3863;

    // 0x1811ae147: add rax, rdx
    rax = v5936;

    // 0x1811ae177: add rdx, r12
    rdx = v5975;

    // 0x1811ae17e: sub r12, rdx
    r12 = v5971;

    // 0x1811ae18b: add rsi, r12
    rsi = v5997;

    // 0x1811ae192: add rax, rcx
    rax = v5924;

    // 0x1811ae195: add rax, rdx
    rax = v6011;

    // 0x1811ae198: add rax, rsi
    rax = v6019;

    // 0x1811ae1a8: add rdx, qword ptr [rbp - 0x30]
    rdx = t135;

    // 0x1811ae1ac: mov r12, r10
    r12 = v5544;

    // 0x1811ae1b6: pop rbp
    rbp = v2057;

    // 0x1803c7334: mov rsp, r12
    rsp = v6053;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5349;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5438;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5501;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5236;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v5531;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5564;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5618;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5651;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5787;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5832;

    // 0x1802925d0: mov rax, rcx
    rax = v6095;

    // 0x1802925d3: mov r9, rcx
    r9 = v6095;

    // 0x180292600: add rcx, r8
    rcx = v6087;

    // 0x180390143: pop rax
    rax = v6159;

    // 0x18039025e: pop rbx
    rbx = v6115;

    // 0x18039025f: pop rax
    rax = v6269;

    // 0x1803901b4: pop rax
    rax = v6396;

    // 0x180a99455: mov rax, qword ptr [r12]
    rax = v6823;

    // 0x180475daf: mov rbp, rsp
    rbp = v6929;

    // 0x180475dbd: mov rdi, qword ptr [r12 + 8]
    rdi = v6081;

    // 0x180475dc9: sub rcx, rdi
    rcx = t136;

    // 0x180475dcc: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v6890;

    // 0x180475dd4: mov r11, r12
    r11 = v6819;

    // 0x180475de9: mov rsi, rdx
    rsi = v6995;

    // 0x180475e18: mov r14, rsi
    r14 = v6997;

    // 0x180475e1e: imul rax, rcx
    rax = v6966;

    // 0x180475e5e: mov rsi, rdi
    rsi = v6962;

    // 0x180475e61: xor rsi, rdx
    rsi = t137;

    // 0x180475e64: imul rsi, rdx
    rsi = t138;

    // 0x180475e68: mov rcx, rsi
    rcx = v7138;

    // 0x180475e6b: shr rcx, 0x3c
    rcx = t139;

    // 0x180475e6f: mov rax, rsi
    rax = v7138;

    // 0x180475e72: shr rax, 0x20
    rax = t140;

    // 0x180475e76: shr rax, cl
    rax = t141;

    // 0x180475e79: xor rax, rsi
    rax = t142;

    // 0x180475e86: mov r9, rdi
    r9 = v6962;

    // 0x180475e89: xor rdi, rsi
    rdi = t143;

    // 0x180475e8c: imul rdi, rsi
    rdi = t144;

    // 0x180475e90: mov rcx, rdi
    rcx = v7185;

    // 0x180475e93: shr rcx, 0x3c
    rcx = t145;

    // 0x180475e97: mov r8, rdi
    r8 = v7185;

    // 0x180475e9a: shr r8, 0x20
    r8 = t146;

    // 0x180475e9e: shr r8, cl
    r8 = t147;

    // 0x180475ea1: imul rax, rdx
    rax = t148;

    // 0x180475ea5: xor r8, rdi
    r8 = t149;

    // 0x180475ea8: imul r8, rsi
    r8 = t150;

    // 0x180475eb6: mov rdi, r9
    rdi = v7176;

    // 0x180475ebd: xor rdi, rdx
    rdi = t151;

    // 0x180475ec0: imul rdi, rdx
    rdi = t152;

    // 0x180475ec4: mov rcx, rdi
    rcx = v7251;

    // 0x180475ec7: shr rcx, 0x3c
    rcx = t153;

    // 0x180475ecb: mov rsi, rdi
    rsi = v7251;

    // 0x180475ece: shr rsi, 0x20
    rsi = t154;

    // 0x180475ed2: shr rsi, cl
    rsi = t155;

    // 0x180475ed5: xor rsi, rdi
    rsi = t156;

    // 0x180475ee2: xor r9, rdi
    r9 = t157;

    // 0x180475ee5: imul r9, rdi
    r9 = t158;

    // 0x180475ee9: mov rcx, r9
    rcx = v7296;

    // 0x180475eec: shr rcx, 0x3c
    rcx = t159;

    // 0x180475ef0: mov r10, r9
    r10 = v7296;

    // 0x180475ef3: shr r10, 0x20
    r10 = t160;

    // 0x180475ef7: shr r10, cl
    r10 = t161;

    // 0x180475efa: imul rsi, rdx
    rsi = t162;

    // 0x180475efe: xor r10, r9
    r10 = t163;

    // 0x180475f01: imul r10, rdi
    r10 = t164;

    // 0x180475f09: xor r8, rax
    r8 = t165;

    // 0x180475f0c: xor rsi, rax
    rsi = t166;

    // 0x180475f0f: xor r10, rax
    r10 = t167;

    // 0x180475f1c: xor r12, r10
    r12 = t168;

    // 0x180475f2d: xor rdi, rsi
    rdi = t169;

    // 0x180475f3e: xor rsi, r8
    rsi = t170;

    // 0x180475f45: mov rdx, qword ptr [r11 + 0x138]
    rdx = v6127;

    // 0x180475f56: mov r9, rdx
    r9 = v7411;

    // 0x180475f59: xor r9, r8
    r9 = t171;

    // 0x180475f5c: imul r9, r8
    r9 = t172;

    // 0x180475f60: mov rcx, r9
    rcx = v7424;

    // 0x180475f63: shr rcx, 0x3c
    rcx = t173;

    // 0x180475f67: mov rax, r9
    rax = v7424;

    // 0x180475f6a: shr rax, 0x20
    rax = t174;

    // 0x180475f6e: shr rax, cl
    rax = t175;

    // 0x180475f7b: mov r11, rdx
    r11 = v7411;

    // 0x180475f7e: xor r11, r10
    r11 = t176;

    // 0x180475f81: imul r11, r10
    r11 = t177;

    // 0x180475f85: mov rcx, r11
    rcx = v7464;

    // 0x180475f88: shr rcx, 0x3c
    rcx = t178;

    // 0x180475f8c: mov rbx, r11
    rbx = v7464;

    // 0x180475f8f: shr rbx, 0x20
    rbx = t179;

    // 0x180475f93: shr rbx, cl
    rbx = t180;

    // 0x180475f96: xor rax, r9
    rax = t181;

    // 0x180475f99: imul rax, r8
    rax = t182;

    // 0x180475f9d: xor rbx, r11
    rbx = t183;

    // 0x180475fa0: imul rbx, r10
    rbx = t184;

    // 0x180475fa4: xor rbx, rax
    rbx = t185;

    // 0x180475fb1: xor r8, rbx
    r8 = t186;

    // 0x180475fbe: mov r10, rdx
    r10 = v7411;

    // 0x180475fc5: xor r10, r9
    r10 = t187;

    // 0x180475fc8: imul r10, r9
    r10 = t188;

    // 0x180475fcc: mov rcx, r10
    rcx = v7553;

    // 0x180475fcf: shr rcx, 0x3c
    rcx = t189;

    // 0x180475fd3: mov r11, r10
    r11 = v7553;

    // 0x180475fd6: shr r11, 0x20
    r11 = t190;

    // 0x180475fda: shr r11, cl
    r11 = t191;

    // 0x180475fdd: xor r11, r10
    r11 = t192;

    // 0x180475fe0: imul r11, r9
    r11 = t193;

    // 0x180475feb: xor r11, rax
    r11 = t194;

    // 0x180475ff8: xor rcx, r11
    rcx = t195;

    // 0x180476005: or rcx, r8
    rcx = t196;

    // 0x180476008: sete r8b
    r8 = t197;

    // 0x180476016: xor rdx, r9
    rdx = t198;

    // 0x180476019: imul rdx, r9
    rdx = t199;

    // 0x18047601d: mov rcx, rdx
    rcx = v7658;

    // 0x180476020: shr rcx, 0x3c
    rcx = t200;

    // 0x180476024: mov r11, rdx
    r11 = v7658;

    // 0x180476027: shr r11, 0x20
    r11 = t201;

    // 0x18047602b: shr r11, cl
    r11 = t202;

    // 0x18047602e: xor r11, rdx
    r11 = t203;

    // 0x180476031: imul r11, r9
    r11 = t204;

    // 0x180476035: and r8b, r14b
    r8 = t205;

    // 0x180476038: xor r11, rax
    r11 = t206;

    // 0x18047604e: sete r10b
    r10 = t207;

    // 0x180476060: or rsi, rdi
    rsi = t208;

    // 0x180476072: mov rdi, r10
    rdi = v7728;

    // 0x180476075: or rdi, rax
    rdi = v7757;

    // 0x180476084: or rsi, r12
    rsi = t209;

    // 0x180476087: setne dl
    rdx = t210;

    // 0x18047608a: or dl, al
    rdx = t211;

    // 0x18047608c: and dl, cl
    rdx = t212;

    // 0x18047608e: movzx eax, dl
    rax = t213;

    // 0x180476091: or rax, rdi
    rax = v7824;

    // 0x18047609e: imul rcx, rax
    rcx = t214;

    // 0x1804760ac: add rdx, rcx
    rdx = t215;

    // 0x1804760b9: imul rcx, rax
    rcx = t216;

    // 0x1804760bd: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6819;

    // 0x1804760c1: imul rdx, qword ptr [rsi + 0x78]
    rdx = t217;

    // 0x1804760d7: add rax, rcx
    rax = t218;

    // 0x1804760e9: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v6544;

    // 0x18047611c: mov r12, rdx
    r12 = v7914;

    // 0x18047611f: mov rdi, rdx
    rdi = v7914;

    // 0x180476145: mov r14, rdi
    r14 = v7940;

    // 0x180476148: mov rbx, rdi
    rbx = v7940;

    // 0x180476190: mov r10, rsi
    r10 = v8091;

    // 0x18047619d: mov r13, qword ptr [rbp - 0x18]
    r13 = v7176;

    // 0x1804761a1: mov rsi, r13
    rsi = v8097;

    // 0x1804761a4: and rsi, rax
    rsi = t219;

    // 0x1804761a7: lea rdi, [r13 + 0x10]
    rdi = t220;

    // 0x1804761ab: and rdi, rax
    rdi = t221;

    // 0x1804761b8: mov rax, r8
    rax = v8119;

    // 0x1804761bb: mov r11, r8
    r11 = v8119;

    // 0x1804761be: imul rax, r10
    rax = v8127;

    // 0x1804761c2: mov r8, r13
    r8 = v8097;

    // 0x1804761c5: shr r8, 0x23
    r8 = t222;

    // 0x1804761cc: adc r8d, 0
    r8 = t223;

    // 0x1804761d0: shl r8, 0x23
    r8 = t224;

    // 0x1804761d4: or r8, rdi
    r8 = t225;

    // 0x1804761d7: sub r8, rdx
    r8 = t226;

    // 0x1804761dd: sub r8, rax
    r8 = t227;

    // 0x1804761e3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7016;

    // 0x1804761eb: add rdx, r8
    rdx = v8183;

    // 0x1804761f2: sub r11, r8
    r11 = v8199;

    // 0x180476234: add rdx, rsi
    rdx = v8289;

    // 0x180476292: mov rax, r8
    rax = v8439;

    // 0x180476298: imul rax, r10
    rax = v8443;

    // 0x1804762d9: mov rax, r8
    rax = v8439;

    // 0x1804762df: imul rax, r10
    rax = v8568;

    // 0x180476300: mov r11, rax
    r11 = v8619;

    // 0x18047632a: mov rax, r8
    rax = v8439;

    // 0x180476330: imul rax, r10
    rax = v8702;

    // 0x180476351: mov r11, rax
    r11 = v8753;

    // 0x18047637b: mov rax, r8
    rax = v8439;

    // 0x180476381: imul rax, r10
    rax = v8836;

    // 0x18047639f: mov r15, rax
    r15 = v8887;

    // 0x1804763c2: mov rax, r8
    rax = v8439;

    // 0x1804763c8: imul rax, r10
    rax = v8959;

    // 0x1804763e6: mov r11, rax
    r11 = v9010;

    // 0x180476409: mov rax, r8
    rax = v8439;

    // 0x180476416: imul rax, r10
    rax = v9082;

    // 0x18047641e: mov rsi, rbx
    rsi = v8010;

    // 0x180476457: mov rax, r8
    rax = v8439;

    // 0x18047645d: imul rax, r10
    rax = v9220;

    // 0x1804764a9: mov r9, r8
    r9 = v8439;

    // 0x1804764ca: add r13, rax
    r13 = v9337;

    // 0x1804764d7: mov r8, qword ptr [rbp - 0x18]
    r8 = v7176;

    // 0x1804764db: mov rdx, r8
    rdx = v9390;

    // 0x1804764de: xor rdx, r10
    rdx = t228;

    // 0x1804764e1: imul rdx, r10
    rdx = t229;

    // 0x1804764e5: mov rcx, rdx
    rcx = v9401;

    // 0x1804764e8: shr rcx, 0x3c
    rcx = t230;

    // 0x1804764ec: mov rax, rdx
    rax = v9401;

    // 0x1804764ef: shr rax, 0x20
    rax = t231;

    // 0x1804764f3: shr rax, cl
    rax = t232;

    // 0x180476500: mov r14, r8
    r14 = v9390;

    // 0x180476503: xor r14, rdi
    r14 = t233;

    // 0x180476506: imul r14, rdi
    r14 = t234;

    // 0x18047650a: mov rcx, r14
    rcx = v9441;

    // 0x18047650d: shr rcx, 0x3c
    rcx = t235;

    // 0x180476511: mov rsi, r14
    rsi = v9441;

    // 0x180476514: shr rsi, 0x20
    rsi = t236;

    // 0x180476518: shr rsi, cl
    rsi = t237;

    // 0x18047651b: xor rax, rdx
    rax = t238;

    // 0x18047651e: imul rax, r10
    rax = t239;

    // 0x180476522: xor rsi, r14
    rsi = t240;

    // 0x180476525: imul rsi, rdi
    rsi = t241;

    // 0x180476529: xor rax, rsi
    rax = t242;

    // 0x180476536: add rcx, rax
    rcx = t243;

    // 0x18047654a: mov rdx, r8
    rdx = v9390;

    // 0x18047654d: xor rdx, rax
    rdx = t244;

    // 0x180476550: imul rdx, rax
    rdx = t245;

    // 0x180476554: mov rcx, rdx
    rcx = v9531;

    // 0x180476557: shr rcx, 0x3c
    rcx = t246;

    // 0x18047655b: mov rdi, rdx
    rdi = v9531;

    // 0x18047655e: shr rdi, 0x20
    rdi = t247;

    // 0x180476562: shr rdi, cl
    rdi = t248;

    // 0x180476565: xor rdi, rdx
    rdi = t249;

    // 0x180476568: imul rdi, rax
    rdi = t250;

    // 0x18047656c: xor rdi, rsi
    rdi = t251;

    // 0x180476579: xor rdx, rdi
    rdx = t252;

    // 0x180476586: mov rdi, r8
    rdi = v9390;

    // 0x180476589: xor rdi, rax
    rdi = t253;

    // 0x18047658c: imul rdi, rax
    rdi = t254;

    // 0x180476590: mov rcx, rdi
    rcx = v9598;

    // 0x180476593: shr rcx, 0x3c
    rcx = t255;

    // 0x180476597: mov r10, rdi
    r10 = v9598;

    // 0x18047659a: shr r10, 0x20
    r10 = t256;

    // 0x18047659e: shr r10, cl
    r10 = t257;

    // 0x1804765a1: xor r10, rdi
    r10 = t258;

    // 0x1804765a4: imul r10, rax
    r10 = t259;

    // 0x1804765a8: xor r10, rsi
    r10 = t260;

    // 0x1804765b5: xor rcx, r10
    rcx = t261;

    // 0x1804765bb: imul r9, qword ptr [rbp - 0xd0]
    r9 = v9654;

    // 0x1804765cd: or rcx, rdx
    rcx = t262;

    // 0x1804765e0: sete r9b
    r9 = t263;

    // 0x1804765ee: mov rdi, r8
    rdi = v9390;

    // 0x1804765f1: mov rax, r8
    rax = v9390;

    // 0x1804765f4: xor rdi, rdx
    rdi = t264;

    // 0x1804765f7: imul rdi, rdx
    rdi = t265;

    // 0x1804765fb: mov rcx, rdi
    rcx = v9710;

    // 0x1804765fe: shr rcx, 0x3c
    rcx = t266;

    // 0x180476602: mov r10, rdi
    r10 = v9710;

    // 0x180476605: shr r10, 0x20
    r10 = t267;

    // 0x180476609: shr r10, cl
    r10 = t268;

    // 0x18047660f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6819;

    // 0x180476613: mov r14, qword ptr [rcx]
    r14 = v6856;

    // 0x18047661d: mov r14, qword ptr [rcx + 0x50]
    r14 = v6380;

    // 0x180476628: mov r8, qword ptr [rcx + 0xa0]
    r8 = v6103;

    // 0x180476636: mov r8, qword ptr [rcx + 0xb8]
    r8 = v6107;

    // 0x180476644: mov r8, qword ptr [rcx + 0xf0]
    r8 = v6393;

    // 0x180476652: mov r8, qword ptr [rcx + 0xf8]
    r8 = v6117;

    // 0x180476660: mov r8, qword ptr [rcx + 0x120]
    r8 = v6123;

    // 0x18047666b: mov r8, qword ptr [rcx + 0x178]
    r8 = v6137;

    // 0x180476692: mov r8, qword ptr [rcx + 0x198]
    r8 = v6875;

    // 0x1804766a0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7056;

    // 0x1804766a8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8213;

    // 0x1804766ac: mov r8, qword ptr [rbp - 0x30]
    r8 = v8301;

    // 0x1804766b0: mov r14, qword ptr [rbp - 0xc0]
    r14 = v8320;

    // 0x1804766bb: xor r10, rdi
    r10 = t269;

    // 0x1804766be: imul r10, rdx
    r10 = t270;

    // 0x1804766c2: xor r10, rsi
    r10 = t271;

    // 0x1804766d4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8421;

    // 0x1804766db: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8451;

    // 0x1804766e2: mov rcx, qword ptr [rsi + rcx]
    rcx = v9909;

    // 0x1804766ed: mov rax, qword ptr [rbp - 0xa8]
    rax = v8548;

    // 0x1804766f4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8576;

    // 0x1804766fb: mov rcx, qword ptr [rcx + rax]
    rcx = v9909;

    // 0x180476706: mov rax, qword ptr [rbp - 0x98]
    rax = v8682;

    // 0x18047670d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8710;

    // 0x180476714: mov rax, qword ptr [rcx + rax]
    rax = v9909;

    // 0x18047671f: mov rax, qword ptr [rbp - 0x88]
    rax = v8816;

    // 0x180476726: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8844;

    // 0x18047672a: mov rcx, qword ptr [rcx + rax]
    rcx = v9909;

    // 0x180476735: mov rax, qword ptr [rbp - 0x78]
    rax = v8967;

    // 0x180476739: mov rcx, qword ptr [rax + r15]
    rcx = v9909;

    // 0x180476744: mov rax, qword ptr [rbp - 0x70]
    rax = v9101;

    // 0x180476748: mov rcx, qword ptr [rax + r11]
    rcx = v9909;

    // 0x180476753: mov rax, qword ptr [rbp - 0x128]
    rax = v9228;

    // 0x18047675a: mov rax, qword ptr [rax + rbx]
    rax = v9909;

    // 0x180476762: mov rax, qword ptr [rbp - 0x118]
    rax = v9662;

    // 0x180476769: mov rcx, qword ptr [rax + r12]
    rcx = v9909;

    // 0x180476782: sete dl
    rdx = t272;

    // 0x180476785: and edx, r9d
    rdx = t273;

    // 0x180476792: mov r8, rsi
    r8 = v10089;

    // 0x180476795: xor r8, rdi
    r8 = v10101;

    // 0x18047679c: mov rcx, r8
    rcx = v10112;

    // 0x1804767a3: mov rax, r8
    rax = v10112;

    // 0x1804767ad: imul rdx, qword ptr [rbp - 0x120]
    rdx = t274;

    // 0x1804767c6: mov r9, rsi
    r9 = v10089;

    // 0x1804767c9: xor r9, rdi
    r9 = v10156;

    // 0x1804767d0: mov rcx, r9
    rcx = v10167;

    // 0x1804767d7: mov r8, r9
    r8 = v10167;

    // 0x1804767e8: mov r14, qword ptr [rbp - 0x50]
    r14 = v6974;

    // 0x1804767ef: mov r11, qword ptr [rbp - 0xd0]
    r11 = v8093;

    // 0x180476807: sub r13, rdx
    r13 = t275;

    // 0x18047680a: add r13, 0x57625
    r13 = t276;

    // 0x180476811: imul r13, rcx
    r13 = v10241;

    // 0x180476838: mov rdi, rsi
    rdi = v10089;

    // 0x18047683b: xor rdi, rax
    rdi = v10276;

    // 0x180476842: mov rcx, rdi
    rcx = v10287;

    // 0x180476849: mov r9, rdi
    r9 = v10287;

    // 0x18047686f: mov rdi, rcx
    rdi = v10351;

    // 0x180476883: mov r9, rsi
    r9 = v10089;

    // 0x180476886: xor r9, rax
    r9 = v10366;

    // 0x18047688d: mov rcx, r9
    rcx = v10377;

    // 0x180476894: mov r10, r9
    r10 = v10377;

    // 0x1804768d0: mov r15, rsi
    r15 = v10089;

    // 0x1804768d3: xor r15, r11
    r15 = v10466;

    // 0x1804768da: mov rcx, r15
    rcx = v10477;

    // 0x1804768e1: mov r10, r15
    r10 = v10477;

    // 0x180476903: mov rax, qword ptr [rbp - 0xf0]
    rax = v9743;

    // 0x18047690a: lea rbx, [rdx + rax]
    rbx = t277;

    // 0x180476912: add rdx, r13
    rdx = t278;

    // 0x180476915: sub r10, rdx
    r10 = t279;

    // 0x180476922: mov r8, qword ptr [rbp - 0x18]
    r8 = v7176;

    // 0x180476926: xor r8, rsi
    r8 = t280;

    // 0x180476929: imul r8, rsi
    r8 = t281;

    // 0x18047692d: mov rcx, r8
    rcx = v10572;

    // 0x180476930: shr rcx, 0x3c
    rcx = t282;

    // 0x180476934: mov r11, r8
    r11 = v10572;

    // 0x180476937: shr r11, 0x20
    r11 = t283;

    // 0x18047693b: shr r11, cl
    r11 = t284;

    // 0x180476948: add rax, r10
    rax = t285;

    // 0x18047694b: xor r11, r8
    r11 = t286;

    // 0x18047694e: imul r11, rsi
    r11 = t287;

    // 0x180476952: xor r11, qword ptr [rbp - 0x40]
    r11 = t288;

    // 0x18047696f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7016;

    // 0x180476976: add rdx, rax
    rdx = v10545;

    // 0x180476983: sub rsi, rdx
    rsi = t289;

    // 0x180476991: mov rcx, r11
    rcx = v10622;

    // 0x180476994: sub rcx, rdx
    rcx = t290;

    // 0x180476997: sub rcx, rsi
    rcx = v10712;

    // 0x1804769a4: add r8, rcx
    r8 = t291;

    // 0x1804769a7: mov r9b, byte ptr [rbp - 2]
    r9 = t292;

    // 0x1804769ab: and r9b, byte ptr [rbp - 1]
    r9 = t293;

    // 0x1804769af: and r9b, byte ptr [rbp - 3]
    r9 = t294;

    // 0x1804769bd: mov r11, qword ptr [rbp - 0x68]
    r11 = v7411;

    // 0x1804769c1: xor r11, r10
    r11 = t295;

    // 0x1804769c4: imul r11, r10
    r11 = t296;

    // 0x1804769c8: mov rcx, r11
    rcx = v10765;

    // 0x1804769cb: shr rcx, 0x3c
    rcx = t297;

    // 0x1804769cf: mov r14, r11
    r14 = v10765;

    // 0x1804769d2: shr r14, 0x20
    r14 = t298;

    // 0x1804769d6: shr r14, cl
    r14 = t299;

    // 0x1804769d9: movzx ecx, r9b
    rcx = t300;

    // 0x1804769e3: mov rdi, rcx
    rdi = v10798;

    // 0x1804769f4: sub r15, rdx
    r15 = t301;

    // 0x1804769f7: sub r15, rcx
    r15 = v10815;

    // 0x1804769fa: xor r14, r11
    r14 = t302;

    // 0x1804769fd: imul r14, r10
    r14 = t303;

    // 0x180476a01: xor r14, qword ptr [rbp - 0xc8]
    r14 = t304;

    // 0x180476a08: sub r14, rdx
    r14 = t305;

    // 0x180476a0b: sub r14, rsi
    r14 = v10849;

    // 0x180476a0e: sub r14, r8
    r14 = v10857;

    // 0x180476a11: mov rsi, qword ptr [rbp - 0x178]
    rsi = v7757;

    // 0x180476a1c: sub r14, r15
    r14 = v10865;

    // 0x180476a29: add rdx, r14
    rdx = t306;

    // 0x180476a2c: add r13, rbx
    r13 = t307;

    // 0x180476a2f: add r13, rax
    r13 = v10897;

    // 0x180476a32: add r13, rcx
    r13 = v10905;

    // 0x180476a35: add r13, r15
    r13 = v10913;

    // 0x180476a38: mov rax, qword ptr [rbp - 0xf8]
    rax = v7728;

    // 0x180476a4d: add r13, rcx
    r13 = t308;

    // 0x180476a50: add r13, rdx
    r13 = v10937;

    // 0x180476a53: mov r9, r13
    r9 = v10945;

    // 0x180476a5d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7176;

    // 0x180476a61: mov r8, qword ptr [rbp - 0x130]
    r8 = v9997;

    // 0x180476a68: sub rdx, r8
    rdx = t309;

    // 0x180476a6b: mov rcx, rsi
    rcx = v10873;

    // 0x180476a6e: mov r11, qword ptr [rbp - 0x30]
    r11 = v10693;

    // 0x180476a72: or rcx, r11
    rcx = v10980;

    // 0x180476a75: mov r14, rdi
    r14 = v10809;

    // 0x180476a7c: or rcx, rdi
    rcx = v10809;

    // 0x180476a7f: or rcx, rax
    rcx = v10929;

    // 0x180476a82: mov rbx, qword ptr [rbp - 0x40]
    rbx = v10642;

    // 0x180476a86: or rcx, rbx
    rcx = v11016;

    // 0x180476a89: mov rax, rcx
    rax = v11018;

    // 0x180476a8c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10059;

    // 0x180476a93: mov r10, qword ptr [rbp - 0x38]
    r10 = v10213;

    // 0x180476a97: imul r12, r10
    r12 = v11029;

    // 0x180476a9b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9782;

    // 0x180476aa2: sub rsi, rdi
    rsi = t310;

    // 0x180476aa5: sub rsi, r12
    rsi = t311;

    // 0x180476aac: or rax, r10
    rax = v11037;

    // 0x180476aaf: mov rcx, rdx
    rcx = v10970;

    // 0x180476ab2: imul rcx, rax
    rcx = v11072;

    // 0x180476ab6: add rcx, r8
    rcx = t312;

    // 0x180476ab9: mov r13, qword ptr [rbp - 0x28]
    r13 = v6819;

    // 0x180476ac5: mov rcx, qword ptr [rbp - 0x188]
    rcx = v7857;

    // 0x180476ad0: mov rcx, qword ptr [rbp - 0x180]
    rcx = v7882;

    // 0x180476ade: mov rcx, qword ptr [rbp - 0x148]
    rcx = v9769;

    // 0x180476ae5: mov rdx, qword ptr [rbp - 0x140]
    rdx = v9873;

    // 0x180476aec: sub rdx, rcx
    rdx = t313;

    // 0x180476aef: mov r9, qword ptr [rbp - 0x100]
    r9 = v7772;

    // 0x180476afa: add rdx, rcx
    rdx = v11136;

    // 0x180476b04: add rsi, r12
    rsi = v11039;

    // 0x180476b11: mov rdx, rbx
    rdx = v11016;

    // 0x180476b14: or rdx, r10
    rdx = v11037;

    // 0x180476b17: mov rbx, r10
    rbx = v11037;

    // 0x180476b1a: mov r10, qword ptr [rbp - 0xe8]
    r10 = v7897;

    // 0x180476b21: imul rdx, r10
    rdx = v11211;

    // 0x180476b2f: mov rcx, rdx
    rcx = v11213;

    // 0x180476b63: mov rdx, r10
    rdx = v11257;

    // 0x180476b66: or r14, r11
    r14 = v10980;

    // 0x180476b71: add rcx, r8
    rcx = v11225;

    // 0x180476b74: sub rdx, r8
    rdx = v11265;

    // 0x180476b7b: add rdx, rcx
    rdx = v11289;

    // 0x180476b85: mov rcx, qword ptr [rbp - 0x158]
    rcx = v9795;

    // 0x180476b8c: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9963;

    // 0x180476b96: imul rcx, rax
    rcx = v11332;

    // 0x180476ba4: mov rcx, qword ptr [rbp - 0x160]
    rcx = v9808;

    // 0x180476bab: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10029;

    // 0x180476bb5: imul rcx, rax
    rcx = v11367;

    // 0x180476bc3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9821;

    // 0x180476bc7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10014;

    // 0x180476bce: sub rcx, rdx
    rcx = t314;

    // 0x180476bd1: imul rcx, rax
    rcx = v11402;

    // 0x180476bd5: add rcx, rdx
    rcx = t315;

    // 0x180476bdc: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7411;

    // 0x180476be0: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10044;

    // 0x180476be7: sub rcx, rdx
    rcx = t316;

    // 0x180476bea: imul rcx, rax
    rcx = v11437;

    // 0x180476bee: add rcx, rdx
    rcx = t317;

    // 0x180476bf5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9834;

    // 0x180476bf9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9980;

    // 0x180476c00: sub rcx, rdx
    rcx = t318;

    // 0x180476c03: imul rcx, rax
    rcx = v11472;

    // 0x180476c07: add rcx, rdx
    rcx = t319;

    // 0x180476c18: mov r13, qword ptr [rbp - 0xd8]
    r13 = v9860;

    // 0x180476c1f: mov rsi, r13
    rsi = v11505;

    // 0x180476c30: mov rax, r13
    rax = v11505;

    // 0x180476c36: mov r8, rax
    r8 = v11517;

    // 0x180476c39: add rdx, rsi
    rdx = v11509;

    // 0x180476c3c: mov r14, qword ptr [rbp - 0xe0]
    r14 = v9847;

    // 0x180476c47: add rcx, rdx
    rcx = v11524;

    // 0x180476c5c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10351;

    // 0x180476c67: mov r11, rdi
    r11 = v11573;

    // 0x180476c78: mov rax, rdi
    rax = v11582;

    // 0x180476c7e: mov r15, rax
    r15 = v11590;

    // 0x180476c8b: mov rax, rdi
    rax = v11582;

    // 0x180476c92: add rdx, rax
    rdx = v11601;

    // 0x180476c99: mov rbx, r11
    rbx = v11613;

    // 0x180476ca0: add rbx, rdx
    rbx = v11605;

    // 0x180476ca3: mov r10, qword ptr [rbp - 0x50]
    r10 = v6974;

    // 0x180476ca7: mov rax, qword ptr [rbp - 0x60]
    rax = v7052;

    // 0x180476cb2: add r15, r8
    r15 = v11522;

    // 0x180476cc2: mov rax, r13
    rax = v11505;

    // 0x180476cc8: mov rsi, rax
    rsi = v11673;

    // 0x180476ccf: add rdx, r12
    rdx = v11680;

    // 0x180476cd6: add rcx, rdx
    rcx = v11684;

    // 0x180476ce7: mov rax, rdi
    rax = v11582;

    // 0x180476ced: mov r14, rax
    r14 = v11712;

    // 0x180476cf0: add rdx, r9
    rdx = v11704;

    // 0x180476cf7: add r11, rdx
    r11 = v11719;

    // 0x180476cfd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7016;

    // 0x180476d03: add rsi, qword ptr [rbp - 0x110]
    rsi = v7089;

    // 0x180476d0a: adc rcx, qword ptr [rbp - 0x108]
    rcx = v7108;

    // 0x180476d11: add rsi, r14
    rsi = v11750;

    // 0x180476d14: adc rcx, r11
    rcx = v11758;

    // 0x180476d17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6819;

    // 0x180476d1b: mov r8, qword ptr [rbp - 0x20]
    r8 = v11414;

    // 0x180476d2e: add r15, rsi
    r15 = v11801;

    // 0x180476d34: mov al, byte ptr [rbp - 2]
    rax = t320;

    // 0x180476d37: and al, byte ptr [rbp - 3]
    rax = t321;

    // 0x180476d3a: and al, byte ptr [rbp - 1]
    rax = t322;

    // 0x180476d3d: movzx r10d, al
    r10 = t323;

    // 0x180476d5c: mov rax, r13
    rax = v11505;

    // 0x180476d62: mov r9, rax
    r9 = v11858;

    // 0x180476d65: add rdx, rdi
    rdx = v11850;

    // 0x180476d68: mov r13, qword ptr [rbp - 0xe0]
    r13 = v9847;

    // 0x180476d73: add r8, rdx
    r8 = v11865;

    // 0x180476d76: sub r14, rsi
    r14 = v11717;

    // 0x180476d79: sbb r11, rcx
    r11 = v11731;

    // 0x180476d7c: add r9, r14
    r9 = v11887;

    // 0x180476d8a: add r15, r9
    r15 = v11923;

    // 0x180476d90: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11635;

    // 0x180476d9a: mov rax, qword ptr [rbp - 0xd8]
    rax = v9860;

    // 0x180476dae: add rdx, r12
    rdx = v11680;

    // 0x180476db5: add r13, rdx
    r13 = v11961;

    // 0x180476db8: add rax, r14
    rax = v11887;

    // 0x180476dbe: mov r12, qword ptr [rbp - 0x28]
    r12 = v6819;

    // 0x180476dc2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11449;

    // 0x180476dce: sub rax, r9
    rax = v11981;

    // 0x180476dd1: sbb r13, r8
    r13 = v11989;

    // 0x180476dd4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11484;

    // 0x180476de8: add rax, r15
    rax = v11927;

    // 0x180476dfe: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v9743;

    // 0x180476e05: mov rax, rdx
    rax = v12087;

    // 0x180476e08: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10074;

    // 0x180476e1f: mov r8, qword ptr [rbp - 0x38]
    r8 = v10213;

    // 0x180476e23: imul rcx, r8
    rcx = v12103;

    // 0x180476e37: mov r9, qword ptr [rbp - 0x18]
    r9 = v11267;

    // 0x180476e3f: add rax, rcx
    rax = v12117;

    // 0x180476e6d: add rdx, qword ptr [rbp - 0x88]
    rdx = t324;

    // 0x180476e74: sub rdx, rcx
    rdx = v12191;

    // 0x180476e77: mov rsi, rdx
    rsi = v12199;

    // 0x180476e84: add rdx, rsi
    rdx = t325;

    // 0x180476e8c: add rcx, rax
    rcx = v12162;

    // 0x180476e9c: add rax, rdx
    rax = v12233;

    // 0x180476eb1: mov rdi, qword ptr [rbp - 0x170]
    rdi = v9756;

    // 0x180476ebb: add rax, qword ptr [rbp - 0x78]
    rax = t326;

    // 0x180476ed1: imul rax, r8
    rax = v12291;

    // 0x180476edf: imul rsi, r8
    rsi = v12297;

    // 0x180476ef5: sub rsi, rcx
    rsi = v12299;

    // 0x180476f10: sub rsi, rdx
    rsi = v12317;

    // 0x180476f13: mov r8, rsi
    r8 = v12347;

    // 0x180476f2e: add rax, rcx
    rax = v12371;

    // 0x180476f31: add rax, rdx
    rax = v12379;

    // 0x180476f34: add rax, rsi
    rax = v12387;

    // 0x180476f44: add rcx, qword ptr [rbp - 0xc8]
    rcx = t327;

    // 0x180476f52: pop rbp
    rbp = v6137;

    // 0x1811ad714: mov rbp, rsp
    rbp = v12434;

    // 0x1811ad71e: mov r8, qword ptr [r12 + 0xc0]
    r8 = v11309;

    // 0x1811ad72d: mov rdi, qword ptr [r12 + 0x138]
    rdi = v11999;

    // 0x1811ad735: mov r9, qword ptr [r12 + 0x198]
    r9 = v12141;

    // 0x1811ad773: mov r11, qword ptr [r12 + 0x170]
    r11 = v6557;

    // 0x1811ad792: imul rdx, r10
    rdx = v12548;

    // 0x1811ad7a7: mov rcx, rdi
    rcx = v12469;

    // 0x1811ad7aa: and rcx, rax
    rcx = t328;

    // 0x1811ad7ad: lea rsi, [r11 + rdi]
    rsi = v12469;

    // 0x1811ad7b8: and rsi, rax
    rsi = t329;

    // 0x1811ad7bb: mov rax, r11
    rax = v12526;

    // 0x1811ad7c2: shr rdi, 0x26
    rdi = t330;

    // 0x1811ad7c9: mov rcx, qword ptr [r12 + 8]
    rcx = v11078;

    // 0x1811ad7ce: adc edi, eax
    rdi = t331;

    // 0x1811ad7d0: shl rdi, 0x26
    rdi = t332;

    // 0x1811ad7d4: or rdi, rsi
    rdi = t333;

    // 0x1811ad7f6: mov rdi, rcx
    rdi = v12634;

    // 0x1811ad7f9: mov rsi, rcx
    rsi = v12634;

    // 0x1811ad7fc: xor rsi, rax
    rsi = t334;

    // 0x1811ad7ff: imul rsi, rax
    rsi = t335;

    // 0x1811ad803: mov rcx, rsi
    rcx = v12695;

    // 0x1811ad806: shr rcx, 0x3c
    rcx = t336;

    // 0x1811ad80a: mov r8, rsi
    r8 = v12695;

    // 0x1811ad80d: shr r8, 0x20
    r8 = t337;

    // 0x1811ad811: shr r8, cl
    r8 = t338;

    // 0x1811ad814: xor r8, rsi
    r8 = t339;

    // 0x1811ad817: imul r8, rax
    r8 = t340;

    // 0x1811ad825: mov rsi, rdi
    rsi = v12684;

    // 0x1811ad828: mov r10, rdi
    r10 = v12684;

    // 0x1811ad82b: xor rsi, rax
    rsi = t341;

    // 0x1811ad82e: imul rsi, rax
    rsi = t342;

    // 0x1811ad832: mov rcx, rsi
    rcx = v12748;

    // 0x1811ad835: shr rcx, 0x3c
    rcx = t343;

    // 0x1811ad839: mov rdi, rsi
    rdi = v12748;

    // 0x1811ad83c: shr rdi, 0x20
    rdi = t344;

    // 0x1811ad840: shr rdi, cl
    rdi = t345;

    // 0x1811ad843: xor rdi, rsi
    rdi = t346;

    // 0x1811ad846: imul rdi, rax
    rdi = t347;

    // 0x1811ad84a: xor rdi, r8
    rdi = t348;

    // 0x1811ad857: xor rax, rdi
    rax = t349;

    // 0x1811ad868: mov rdi, r10
    rdi = v12739;

    // 0x1811ad86b: mov rbx, r10
    rbx = v12739;

    // 0x1811ad872: xor rdi, rax
    rdi = t350;

    // 0x1811ad875: imul rdi, rax
    rdi = t351;

    // 0x1811ad879: mov rcx, rdi
    rcx = v12839;

    // 0x1811ad87c: shr rcx, 0x3c
    rcx = t352;

    // 0x1811ad880: mov rsi, rdi
    rsi = v12839;

    // 0x1811ad883: shr rsi, 0x20
    rsi = t353;

    // 0x1811ad887: shr rsi, cl
    rsi = t354;

    // 0x1811ad88a: xor rsi, rdi
    rsi = t355;

    // 0x1811ad88d: imul rsi, rax
    rsi = t356;

    // 0x1811ad891: mov r10, r8
    r10 = v12731;

    // 0x1811ad898: xor rsi, r8
    rsi = t357;

    // 0x1811ad8a5: mov r8, rbx
    r8 = v12819;

    // 0x1811ad8a8: xor r8, rdi
    r8 = t358;

    // 0x1811ad8ab: imul r8, rdi
    r8 = t359;

    // 0x1811ad8af: mov rcx, r8
    rcx = v12910;

    // 0x1811ad8b2: shr rcx, 0x3c
    rcx = t360;

    // 0x1811ad8b6: mov rax, r8
    rax = v12910;

    // 0x1811ad8b9: shr rax, 0x20
    rax = t361;

    // 0x1811ad8bd: shr rax, cl
    rax = t362;

    // 0x1811ad8ca: xor r13, rsi
    r13 = t363;

    // 0x1811ad8d1: xor rax, r8
    rax = t364;

    // 0x1811ad8d4: imul rax, rdi
    rax = t365;

    // 0x1811ad8d8: xor rax, r10
    rax = t366;

    // 0x1811ad8e5: mov rdi, r11
    rdi = v12526;

    // 0x1811ad8e8: xor rdi, rsi
    rdi = v12977;

    // 0x1811ad8ef: mov rcx, rdi
    rcx = v12988;

    // 0x1811ad8f6: mov r8, rdi
    r8 = v12988;

    // 0x1811ad90a: xor r15, rax
    r15 = t367;

    // 0x1811ad922: mov rdi, r11
    rdi = v12526;

    // 0x1811ad925: xor rdi, rsi
    rdi = v13048;

    // 0x1811ad92c: mov rcx, rdi
    rcx = v13059;

    // 0x1811ad933: mov rax, rdi
    rax = v13059;

    // 0x1811ad947: mov r10, r8
    r10 = v13044;

    // 0x1811ad954: mov rdi, r11
    rdi = v12526;

    // 0x1811ad95b: xor rdi, rsi
    rdi = v13108;

    // 0x1811ad962: mov rcx, rdi
    rcx = v13130;

    // 0x1811ad969: mov r8, rdi
    r8 = v13130;

    // 0x1811ad9ae: sete bl
    rbx = t368;

    // 0x1811ad9bb: xor r11, rsi
    r11 = v13244;

    // 0x1811ad9c2: mov rcx, r11
    rcx = v13253;

    // 0x1811ad9c9: mov r8, r11
    r8 = v13253;

    // 0x1811ad9da: and bl, r14b
    rbx = t368;

    // 0x1811ada09: mov rax, rsi
    rax = v13323;

    // 0x1811ada0c: or rax, rcx
    rax = v13341;

    // 0x1811ada0f: mov rcx, rax
    rcx = v13356;

    // 0x1811ada41: mov rax, qword ptr [r12 + 0x80]
    rax = v11123;

    // 0x1811ada49: add rax, rsi
    rax = v13398;

    // 0x1811ada60: mov rax, qword ptr [rbp - 0x10]
    rax = v12797;

    // 0x1811ada64: or rax, r15
    rax = t369;

    // 0x1811ada67: or rax, r13
    rax = t370;

    // 0x1811ada6a: setne al
    rax = t371;

    // 0x1811ada6d: or al, dl
    rax = t371;

    // 0x1811ada6f: and al, r11b
    rax = t372;

    // 0x1811ada72: movzx eax, al
    rax = t373;

    // 0x1811ada75: or rax, rcx
    rax = v13487;

    // 0x1811ada82: imul rcx, rax
    rcx = t374;

    // 0x1811ada90: add rax, rcx
    rax = t375;

    // 0x1811adaa3: mov rdi, qword ptr [r12 + 0x50]
    rdi = v6380;

    // 0x1811adabb: mov rcx, rdi
    rcx = v13527;

    // 0x1811adadd: mov r9, rdi
    r9 = v13527;

    // 0x1811adb04: or r15, r8
    r15 = v13646;

    // 0x1811adb49: mov rdx, qword ptr [r12]
    rdx = v10953;

    // 0x1811adb51: mov rdx, qword ptr [r12 + 0x38]
    rdx = v6087;

    // 0x1811adb5d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v11110;

    // 0x1811adb69: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v11154;

    // 0x1811adb78: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v6195;

    // 0x1811adb87: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v11344;

    // 0x1811adb96: mov r10, qword ptr [r12 + 0x178]
    r10 = v12028;

    // 0x1811adb9e: mov rdx, qword ptr [r12 + 0x190]
    rdx = v6163;

    // 0x1811adbb7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12652;

    // 0x1811adbbb: mov r11, qword ptr [rbp - 0x28]
    r11 = v12560;

    // 0x1811adbd7: or r14, rax
    r14 = v13883;

    // 0x1811adbe8: mov r11, rdx
    r11 = v13908;

    // 0x1811adbfb: mov rax, rcx
    rax = v13941;

    // 0x1811adc26: or rsi, rax
    rsi = v13998;

    // 0x1811adc29: mov rax, rdx
    rax = v13908;

    // 0x1811adc41: mov rdi, r10
    rdi = v13840;

    // 0x1811adc44: mov r9, r10
    r9 = v13840;

    // 0x1811adc47: xor r9, r8
    r9 = t376;

    // 0x1811adc4a: imul r9, r8
    r9 = t377;

    // 0x1811adc4e: mov rcx, r9
    rcx = v14057;

    // 0x1811adc51: shr rcx, 0x3c
    rcx = t378;

    // 0x1811adc55: mov rdx, r9
    rdx = v14057;

    // 0x1811adc58: shr rdx, 0x20
    rdx = t379;

    // 0x1811adc5c: shr rdx, cl
    rdx = t380;

    // 0x1811adc69: mov rax, rdi
    rax = v14046;

    // 0x1811adc6c: xor rax, r10
    rax = t381;

    // 0x1811adc6f: imul rax, r10
    rax = t382;

    // 0x1811adc73: mov rcx, rax
    rcx = v14097;

    // 0x1811adc76: shr rcx, 0x3c
    rcx = t383;

    // 0x1811adc7a: mov rbx, rax
    rbx = v14097;

    // 0x1811adc7d: shr rbx, 0x20
    rbx = t384;

    // 0x1811adc81: shr rbx, cl
    rbx = t385;

    // 0x1811adc84: xor rdx, r9
    rdx = t386;

    // 0x1811adc87: imul rdx, r8
    rdx = t387;

    // 0x1811adc8b: xor rbx, rax
    rbx = t388;

    // 0x1811adc8e: imul rbx, r10
    rbx = t389;

    // 0x1811adc92: xor rbx, rdx
    rbx = t390;

    // 0x1811adc9f: add r9, rbx
    r9 = t391;

    // 0x1811adcac: mov r8, rdi
    r8 = v14046;

    // 0x1811adcaf: xor r8, rax
    r8 = t392;

    // 0x1811adcb2: imul r8, rax
    r8 = t393;

    // 0x1811adcb6: mov rcx, r8
    rcx = v14176;

    // 0x1811adcb9: shr rcx, 0x3c
    rcx = t394;

    // 0x1811adcbd: mov r10, r8
    r10 = v14176;

    // 0x1811adcc0: shr r10, 0x20
    r10 = t395;

    // 0x1811adcc4: shr r10, cl
    r10 = t396;

    // 0x1811adcc7: xor r10, r8
    r10 = t397;

    // 0x1811adcca: imul r10, rax
    r10 = t398;

    // 0x1811adcce: xor r10, rdx
    r10 = t399;

    // 0x1811adcdb: xor rax, r10
    rax = t400;

    // 0x1811adce8: mov r10, rdi
    r10 = v14046;

    // 0x1811adcf2: xor r10, r8
    r10 = t401;

    // 0x1811adcf5: imul r10, r8
    r10 = t402;

    // 0x1811adcf9: mov rcx, r10
    rcx = v14254;

    // 0x1811adcfc: shr rcx, 0x3c
    rcx = t403;

    // 0x1811add00: mov rbx, r10
    rbx = v14254;

    // 0x1811add03: shr rbx, 0x20
    rbx = t404;

    // 0x1811add07: shr rbx, cl
    rbx = t405;

    // 0x1811add0a: xor rbx, r10
    rbx = t406;

    // 0x1811add0d: imul rbx, r8
    rbx = t407;

    // 0x1811add11: xor rbx, rdx
    rbx = t408;

    // 0x1811add1e: xor rcx, rbx
    rcx = t409;

    // 0x1811add23: or rcx, rax
    rcx = t410;

    // 0x1811add26: sete bl
    rbx = t411;

    // 0x1811add33: mov r8, rdi
    r8 = v14046;

    // 0x1811add36: xor r8, rax
    r8 = t412;

    // 0x1811add39: imul r8, rax
    r8 = t413;

    // 0x1811add3d: mov rcx, r8
    rcx = v14337;

    // 0x1811add40: shr rcx, 0x3c
    rcx = t414;

    // 0x1811add44: mov r10, r8
    r10 = v14337;

    // 0x1811add47: shr r10, 0x20
    r10 = t415;

    // 0x1811add4b: shr r10, cl
    r10 = t416;

    // 0x1811add4e: xor r10, r8
    r10 = t417;

    // 0x1811add51: imul r10, rax
    r10 = t418;

    // 0x1811add55: xor r10, rdx
    r10 = t419;

    // 0x1811add67: sete al
    rax = t420;

    // 0x1811add6a: and eax, ebx
    rax = t421;

    // 0x1811add6c: imul rax, r9
    rax = t422;

    // 0x1811add70: mov r8, qword ptr [rbp - 0x80]
    r8 = v12941;

    // 0x1811add74: or r8, qword ptr [rbp - 0x10]
    r8 = t423;

    // 0x1811add7c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12471;

    // 0x1811add82: mov rdi, qword ptr [rbp - 0x40]
    rdi = v12513;

    // 0x1811add92: sub r9, rax
    r9 = t424;

    // 0x1811add95: add r9, 0x2e29e
    r9 = t425;

    // 0x1811add9c: imul r9, rdx
    r9 = v14458;

    // 0x1811adda0: mov rbx, rdx
    rbx = v14441;

    // 0x1811adda5: or r8, qword ptr [rbp - 0x20]
    r8 = t426;

    // 0x1811addba: sete dl
    rdx = t427;

    // 0x1811addbd: mov r8, rdx
    r8 = v14512;

    // 0x1811addc0: mov r10, qword ptr [rbp - 0x88]
    r10 = v13398;

    // 0x1811addc7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v14029;

    // 0x1811addcb: add r10, qword ptr [rcx + rsi]
    r10 = v14516;

    // 0x1811addd9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12739;

    // 0x1811adddd: xor rsi, rdx
    rsi = t428;

    // 0x1811adde0: imul rsi, rdx
    rsi = t429;

    // 0x1811adde4: mov rcx, rsi
    rcx = v14539;

    // 0x1811adde7: shr rcx, 0x3c
    rcx = t430;

    // 0x1811addeb: mov r14, rsi
    r14 = v14539;

    // 0x1811addee: shr r14, 0x20
    r14 = t431;

    // 0x1811addf2: shr r14, cl
    r14 = t432;

    // 0x1811addf5: mov r11, r8
    r11 = v14514;

    // 0x1811addf8: and r11d, edi
    r11 = t433;

    // 0x1811addff: xor r14, rsi
    r14 = t434;

    // 0x1811ade02: imul r14, rdx
    r14 = t435;

    // 0x1811ade06: xor r14, qword ptr [rbp - 0x38]
    r14 = t436;

    // 0x1811ade0e: add r9, rax
    r9 = t437;

    // 0x1811ade11: mov rax, r14
    rax = v14600;

    // 0x1811ade14: sub rax, r9
    rax = t438;

    // 0x1811ade21: mov r8, qword ptr [rbp - 0x60]
    r8 = v12526;

    // 0x1811ade25: xor r8, rdi
    r8 = v14636;

    // 0x1811ade2c: mov rcx, r8
    rcx = v14647;

    // 0x1811ade33: mov rdx, r8
    rdx = v14647;

    // 0x1811ade47: add rsi, rax
    rsi = t439;

    // 0x1811ade4a: imul rsi, r11
    rsi = t440;

    // 0x1811ade4e: lea rax, [r9 + rsi]
    rax = t441;

    // 0x1811ade5c: sub rcx, rax
    rcx = t442;

    // 0x1811ade83: sub rdx, r9
    rdx = t443;

    // 0x1811ade86: sub rdx, rsi
    rdx = t444;

    // 0x1811ade89: sub rdx, rcx
    rdx = v14753;

    // 0x1811ade96: add rsi, rdx
    rsi = t445;

    // 0x1811ade99: add rax, qword ptr [rbp - 0x18]
    rax = t446;

    // 0x1811ade9d: add rax, rcx
    rax = v14779;

    // 0x1811adeaa: add r12, rax
    r12 = t447;

    // 0x1811adeb2: add r12, rsi
    r12 = v14797;

    // 0x1811adeb9: mov r8, r10
    r8 = v14520;

    // 0x1811adebc: imul r8, rbx
    r8 = v14828;

    // 0x1811adec0: mov r15, qword ptr [rbp - 0xe0]
    r15 = v13419;

    // 0x1811adedb: mov r10, qword ptr [rbp - 0x50]
    r10 = v12471;

    // 0x1811adee2: mov rsi, qword ptr [rbp - 0x100]
    rsi = v12456;

    // 0x1811adee9: mov rdx, rsi
    rdx = v14863;

    // 0x1811adeec: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v13801;

    // 0x1811adef3: sub rsi, rdi
    rsi = t448;

    // 0x1811adef6: add rsi, rax
    rsi = t449;

    // 0x1811adf03: add rax, rsi
    rax = t450;

    // 0x1811adf06: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v13356;

    // 0x1811adf11: add rax, rdi
    rax = v14867;

    // 0x1811adf14: mov rsi, rdi
    rsi = v14867;

    // 0x1811adf17: mov r13, qword ptr [rbp - 0xf8]
    r13 = v12469;

    // 0x1811adf1e: sub rsi, r13
    rsi = t451;

    // 0x1811adf21: imul rsi, rbx
    rsi = v14913;

    // 0x1811adf25: mov r14, rbx
    r14 = v14470;

    // 0x1811adf28: add rsi, r13
    rsi = t452;

    // 0x1811adf2b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v13775;

    // 0x1811adf32: sub r9, rsi
    r9 = t453;

    // 0x1811adf35: mov rbx, qword ptr [rbp - 0x48]
    rbx = v14571;

    // 0x1811adf39: imul r9, rbx
    r9 = t454;

    // 0x1811adf50: sub rdi, rsi
    rdi = t455;

    // 0x1811adf53: add rsi, r9
    rsi = t456;

    // 0x1811adf56: sub rdi, r9
    rdi = t457;

    // 0x1811adf63: add r9, rdi
    r9 = t458;

    // 0x1811adf6a: add r9, rsi
    r9 = v14984;

    // 0x1811adf6d: mov r11, qword ptr [rbp - 0x28]
    r11 = v11997;

    // 0x1811adf78: mov r9, qword ptr [rbp - 0x60]
    r9 = v12526;

    // 0x1811adf7c: mov r10, qword ptr [rbp - 0x20]
    r10 = v14486;

    // 0x1811adf80: sub r10, r9
    r10 = v15048;

    // 0x1811adf87: mov r12, r14
    r12 = v14925;

    // 0x1811adf8a: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v13788;

    // 0x1811adf91: sub rdi, r9
    rdi = v15064;

    // 0x1811adf94: sub rdi, r10
    rdi = v15066;

    // 0x1811adf97: add r10, r9
    r10 = v15046;

    // 0x1811adf9a: mov rsi, rcx
    rsi = v14895;

    // 0x1811adf9d: or rsi, rbx
    rsi = v14945;

    // 0x1811adfa0: imul rdi, rsi
    rdi = t459;

    // 0x1811adfa4: add rdi, r10
    rdi = v15099;

    // 0x1811adfaf: sub rdx, r15
    rdx = v14968;

    // 0x1811adfbf: add r8, r15
    r8 = v14844;

    // 0x1811adfd3: add rdx, rdi
    rdx = v15162;

    // 0x1811adfe4: mov rax, qword ptr [rbp - 0xf0]
    rax = v13512;

    // 0x1811adff2: mov r10, r11
    r10 = v15022;

    // 0x1811adff5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13827;

    // 0x1811adffc: mov rax, rdx
    rax = v15211;

    // 0x1811adfff: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v13814;

    // 0x1811ae00d: add rax, rdi
    rax = v15215;

    // 0x1811ae01e: sub rdx, r9
    rdx = v15211;

    // 0x1811ae021: or rax, rsi
    rax = v15092;

    // 0x1811ae024: or rsi, r14
    rsi = t460;

    // 0x1811ae02b: add rsi, r9
    rsi = v15046;

    // 0x1811ae035: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14499;

    // 0x1811ae039: sub r13, rdx
    r13 = v14911;

    // 0x1811ae03c: imul rax, r13
    rax = t461;

    // 0x1811ae040: add rax, rdx
    rax = v15312;

    // 0x1811ae04a: mov r11, qword ptr [rbp - 0x58]
    r11 = v12652;

    // 0x1811ae04e: sub r9, r11
    r9 = t462;

    // 0x1811ae051: mov rax, rbx
    rax = v14945;

    // 0x1811ae054: or rax, r14
    rax = t463;

    // 0x1811ae057: imul rax, r9
    rax = t464;

    // 0x1811ae065: mov r9, qword ptr [rbp - 0x50]
    r9 = v12471;

    // 0x1811ae0a1: imul r9d, dword ptr [rbp - 0x98]
    r9 = t465;

    // 0x1811ae0a9: xor r9, rsi
    r9 = t466;

    // 0x1811ae0ac: sub r9, r11
    r9 = t467;

    // 0x1811ae0af: sub r9, rax
    r9 = t468;

    // 0x1811ae0b6: add r9, rax
    r9 = v15354;

    // 0x1811ae0b9: add r9, r11
    r9 = t469;

    // 0x1811ae0c3: mov r8, qword ptr [rbp - 0xd0]
    r8 = v13842;

    // 0x1811ae0da: mov rsi, rcx
    rsi = v14895;

    // 0x1811ae0e1: add rax, r8
    rax = v15471;

    // 0x1811ae0eb: mov r8, qword ptr [rbp - 0x18]
    r8 = v13762;

    // 0x1811ae0ef: mov rax, qword ptr [rbp - 0x40]
    rax = v14600;

    // 0x1811ae0f3: add rax, r8
    rax = t470;

    // 0x1811ae0f6: sub rdi, rax
    rdi = t471;

    // 0x1811ae0f9: mov rcx, rax
    rcx = v15520;

    // 0x1811ae106: add rax, rdi
    rax = t472;

    // 0x1811ae113: add rdx, rcx
    rdx = t473;

    // 0x1811ae11a: mov rdi, rsi
    rdi = v15491;

    // 0x1811ae11d: add rdx, rax
    rdx = v15550;

    // 0x1811ae127: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14726;

    // 0x1811ae130: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v13527;

    // 0x1811ae137: add r8, rcx
    r8 = t474;

    // 0x1811ae144: add rax, r8
    rax = t475;

    // 0x1811ae147: add rax, rdx
    rax = v15601;

    // 0x1811ae15b: imul rax, r14
    rax = v15628;

    // 0x1811ae169: imul r12, rdx
    r12 = v15634;

    // 0x1811ae17a: imul rdx, rbx
    rdx = t476;

    // 0x1811ae17e: sub r12, rdx
    r12 = t477;

    // 0x1811ae18b: add rsi, r12
    rsi = t478;

    // 0x1811ae195: add rax, rdx
    rax = t479;

    // 0x1811ae198: add rax, rsi
    rax = v15684;

    // 0x1811ae1a5: add rdx, rax
    rdx = t480;

    // 0x1811ae1a8: add rdx, qword ptr [rbp - 0x30]
    rdx = t481;

    // 0x1811ae1ac: mov r12, r10
    r12 = v15209;

    // 0x1811ae1b6: pop rbp
    rbp = v12429;

    // 0x1803f55d2: mov rsp, r12
    rsp = v15718;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11078;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15014;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15103;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15166;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6169;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14901;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15196;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15229;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v15283;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11379;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11784;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15316;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15452;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12028;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v15497;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v15762;

    // 0x18000fb7c: mov r9, rcx
    r9 = v15760;

    // 0x18000fb89: mov rdx, r8
    rdx = v15752;

    // 0x18000fb8c: imul rdx, rax
    rdx = t482;

    // 0x18000fb90: mov r10, rdx
    r10 = v15868;

    // 0x18000fb93: shr r10, 0x20
    r10 = t483;

    // 0x18000fb97: mov rcx, rdx
    rcx = v15868;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t484;

    // 0x18000fb9e: shr r10, cl
    r10 = t485;

    // 0x18000fba1: xor r10, rdx
    r10 = t486;

    // 0x18000fba4: imul r10, rax
    r10 = t487;

    // 0x18000fba8: xor r10, r8
    r10 = t488;

    // 0x18000fbb5: imul rax, r10
    rax = t489;

    // 0x18000fbc3: xor rcx, rax
    rcx = t490;

    // 0x18000fbd0: imul rax, r10
    rax = t491;

    // 0x18000fbde: xor r8, rax
    r8 = t492;

    // 0x18000fbeb: imul rax, r10
    rax = t493;

    // 0x18000fbf9: xor rsi, rax
    rsi = t494;

    // 0x18000fbfc: mov r10, rcx
    r10 = v15923;

    // 0x18000fc04: mov rax, r10
    rax = v15960;

    // 0x18000fc07: mul r9
    rax = t495;
    rdx = t496;

    // 0x18000fc0a: div r11
    rax = t497;
    rdx = t498;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t499;
    *(uint8_t*)0x7fff001fee4e = t500;
    *(uint8_t*)0x7fff001fee4d = t501;
    *(uint8_t*)0x7fff001fee4c = t502;
    *(uint8_t*)0x7fff001fee4b = t503;
    *(uint8_t*)0x7fff001fee4a = t504;
    *(uint8_t*)0x7fff001fee49 = t505;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t506;
    *(uint8_t*)0x7fff001fee7e = t507;
    *(uint8_t*)0x7fff001fee7d = t508;
    *(uint8_t*)0x7fff001fee7c = t509;
    *(uint8_t*)0x7fff001fee7b = t510;
    *(uint8_t*)0x7fff001fee7a = t511;
    *(uint8_t*)0x7fff001fee79 = t512;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t513;
    *(uint8_t*)0x7fff001fee26 = t514;
    *(uint8_t*)0x7fff001fee25 = t515;
    *(uint8_t*)0x7fff001fee24 = t516;
    *(uint8_t*)0x7fff001fee23 = t517;
    *(uint8_t*)0x7fff001fee22 = t518;
    *(uint8_t*)0x7fff001fee21 = t519;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t520;
    *(uint8_t*)0x7fff001feebe = t521;
    *(uint8_t*)0x7fff001feebd = t522;
    *(uint8_t*)0x7fff001feebc = t523;
    *(uint8_t*)0x7fff001feebb = t524;
    *(uint8_t*)0x7fff001feeba = t525;
    *(uint8_t*)0x7fff001feeb9 = t526;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t527;
    *(uint8_t*)0x7fff001feec6 = t528;
    *(uint8_t*)0x7fff001feec5 = t529;
    *(uint8_t*)0x7fff001feec4 = t530;
    *(uint8_t*)0x7fff001feec3 = t531;
    *(uint8_t*)0x7fff001feec2 = t532;
    *(uint8_t*)0x7fff001feec1 = t533;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t534;
    *(uint8_t*)0x7fff001feee6 = t535;
    *(uint8_t*)0x7fff001feee5 = t536;
    *(uint8_t*)0x7fff001feee4 = t537;
    *(uint8_t*)0x7fff001feee3 = t538;
    *(uint8_t*)0x7fff001feee2 = t539;
    *(uint8_t*)0x7fff001feee1 = t540;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t541;
    *(uint8_t*)0x7fff001feefe = t542;
    *(uint8_t*)0x7fff001feefd = t543;
    *(uint8_t*)0x7fff001feefc = t544;
    *(uint8_t*)0x7fff001feefb = t545;
    *(uint8_t*)0x7fff001feefa = t546;
    *(uint8_t*)0x7fff001feef9 = t547;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t548;
    *(uint8_t*)0x7fff001fef0e = t549;
    *(uint8_t*)0x7fff001fef0d = t550;
    *(uint8_t*)0x7fff001fef0c = t551;
    *(uint8_t*)0x7fff001fef0b = t552;
    *(uint8_t*)0x7fff001fef0a = t553;
    *(uint8_t*)0x7fff001fef09 = t554;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t555;
    *(uint8_t*)0x7fff001fef36 = t556;
    *(uint8_t*)0x7fff001fef35 = t557;
    *(uint8_t*)0x7fff001fef34 = t558;
    *(uint8_t*)0x7fff001fef33 = t559;
    *(uint8_t*)0x7fff001fef32 = t560;
    *(uint8_t*)0x7fff001fef31 = t561;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t562;
    *(uint8_t*)0x7fff001fef66 = t563;
    *(uint8_t*)0x7fff001fef65 = t564;
    *(uint8_t*)0x7fff001fef64 = t565;
    *(uint8_t*)0x7fff001fef63 = t566;
    *(uint8_t*)0x7fff001fef62 = t567;
    *(uint8_t*)0x7fff001fef61 = t568;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t569;
    *(uint8_t*)0x7fff001fef7e = t570;
    *(uint8_t*)0x7fff001fef7d = t571;
    *(uint8_t*)0x7fff001fef7c = t572;
    *(uint8_t*)0x7fff001fef7b = t573;
    *(uint8_t*)0x7fff001fef7a = t574;
    *(uint8_t*)0x7fff001fef79 = t575;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t576;
    *(uint8_t*)0x7fff001fefbe = t577;
    *(uint8_t*)0x7fff001fefbd = t578;
    *(uint8_t*)0x7fff001fefbc = t579;
    *(uint8_t*)0x7fff001fefbb = t580;
    *(uint8_t*)0x7fff001fefba = t581;
    *(uint8_t*)0x7fff001fefb9 = t582;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803a65ce: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18016fac8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18016fad9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811ad713: push rbp
    *(uint8_t*)0x7fff001fee37 = t576;
    *(uint8_t*)0x7fff001fee36 = t577;
    *(uint8_t*)0x7fff001fee35 = t578;
    *(uint8_t*)0x7fff001fee34 = t579;
    *(uint8_t*)0x7fff001fee33 = t580;
    *(uint8_t*)0x7fff001fee32 = t581;
    *(uint8_t*)0x7fff001fee31 = t582;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811ad726: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x1811ad754: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcfa36cca0eba86b1;

    // 0x1811ad768: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcfa36cca0eba86b2;

    // 0x1811ad76f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2849;

    // 0x1811ad799: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2896;

    // 0x1811ad7b1: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t583;
    *(uint8_t*)0x7fff001fed3e = t584;
    *(uint8_t*)0x7fff001fed3d = t585;
    *(uint8_t*)0x7fff001fed3c = t586;
    *(uint8_t*)0x7fff001fed3b = t587;
    *(uint8_t*)0x7fff001fed3a = t588;
    *(uint8_t*)0x7fff001fed39 = t589;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x1811ad7c6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ad7ce: adc edi, eax
    *(bytes<0>*)<sym> = t590;

    // 0x1811ad7d7: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t591;
    *(uint8_t*)0x7fff001fedde = t592;
    *(uint8_t*)0x7fff001feddd = t593;
    *(uint8_t*)0x7fff001feddc = t594;
    *(uint8_t*)0x7fff001feddb = t595;
    *(uint8_t*)0x7fff001fedda = t596;
    *(uint8_t*)0x7fff001fedd9 = t597;
    *(uint64_t*)0x7fff001fedd8 = v2988;

    // 0x1811ad7e5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x655c46ffd5402a8c;

    // 0x1811ad85a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t598;
    *(uint8_t*)0x7fff001fee26 = t599;
    *(uint8_t*)0x7fff001fee25 = t600;
    *(uint8_t*)0x7fff001fee24 = t601;
    *(uint8_t*)0x7fff001fee23 = t602;
    *(uint8_t*)0x7fff001fee22 = t603;
    *(uint8_t*)0x7fff001fee21 = t604;
    *(uint64_t*)0x7fff001fee20 = v3133;

    // 0x1811ad86e: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t605;
    *(uint8_t*)0x7fff001fedee = t606;
    *(uint8_t*)0x7fff001feded = t607;
    *(uint8_t*)0x7fff001fedec = t608;
    *(uint8_t*)0x7fff001fedeb = t609;
    *(uint8_t*)0x7fff001fedea = t610;
    *(uint8_t*)0x7fff001fede9 = t611;
    *(uint64_t*)0x7fff001fede8 = v3075;

    // 0x1811ad894: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t612;
    *(uint8_t*)0x7fff001fedfe = t613;
    *(uint8_t*)0x7fff001fedfd = t614;
    *(uint8_t*)0x7fff001fedfc = t615;
    *(uint8_t*)0x7fff001fedfb = t616;
    *(uint8_t*)0x7fff001fedfa = t617;
    *(uint8_t*)0x7fff001fedf9 = t618;
    *(uint64_t*)0x7fff001fedf8 = v3067;

    // 0x1811ad8cd: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t619;
    *(uint8_t*)0x7fff001fedb6 = t620;
    *(uint8_t*)0x7fff001fedb5 = t621;
    *(uint8_t*)0x7fff001fedb4 = t622;
    *(uint8_t*)0x7fff001fedb3 = t623;
    *(uint8_t*)0x7fff001fedb2 = t624;
    *(uint8_t*)0x7fff001fedb1 = t625;
    *(uint64_t*)0x7fff001fedb0 = v3277;

    // 0x1811ad90d: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t626;
    *(uint8_t*)0x7fff001fee16 = t627;
    *(uint8_t*)0x7fff001fee15 = t628;
    *(uint8_t*)0x7fff001fee14 = t629;
    *(uint8_t*)0x7fff001fee13 = t630;
    *(uint8_t*)0x7fff001fee12 = t631;
    *(uint8_t*)0x7fff001fee11 = t632;
    *(uint64_t*)0x7fff001fee10 = v3355;

    // 0x1811ad957: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v2862;

    // 0x1811ad98a: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3442;

    // 0x1811ad9a4: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1811ad9ea: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe6f9be42f8c8b14a;

    // 0x1811ad9fb: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3659;

    // 0x1811ada02: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3677;

    // 0x1811ada12: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3692;

    // 0x1811ada26: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3714;

    // 0x1811ada3a: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3734;

    // 0x1811ada4c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t633;
    *(uint8_t*)0x7fff001fed56 = t634;
    *(uint8_t*)0x7fff001fed55 = t635;
    *(uint8_t*)0x7fff001fed54 = t636;
    *(uint8_t*)0x7fff001fed53 = t637;
    *(uint8_t*)0x7fff001fed52 = t638;
    *(uint8_t*)0x7fff001fed51 = t639;
    *(uint64_t*)0x7fff001fed50 = v3755;

    // 0x1811ada72: movzx eax, al
    *(bytes<0>*)<sym> = t640;
    *(bytes<0>*)<sym> = t641;

    // 0x1811ada9c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t642;
    *(uint8_t*)0x7fff001fed46 = t643;
    *(uint8_t*)0x7fff001fed45 = t644;
    *(uint8_t*)0x7fff001fed44 = t645;
    *(uint8_t*)0x7fff001fed43 = t646;
    *(uint8_t*)0x7fff001fed42 = t647;
    *(uint8_t*)0x7fff001fed41 = t648;
    *(uint64_t*)0x7fff001fed40 = v3848;

    // 0x1811adac6: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfe325117;

    // 0x1811adae4: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1811adb20: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v3863;

    // 0x1811adb2a: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xfe32511f;

    // 0x1811adb3f: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1811adb4d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4098;

    // 0x1811adb56: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t649;
    *(uint8_t*)0x7fff001fed8e = t650;
    *(uint8_t*)0x7fff001fed8d = t651;
    *(uint8_t*)0x7fff001fed8c = t652;
    *(uint8_t*)0x7fff001fed8b = t653;
    *(uint8_t*)0x7fff001fed8a = t654;
    *(uint8_t*)0x7fff001fed89 = t655;
    *(uint64_t*)0x7fff001fed88 = v4111;

    // 0x1811adb62: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t656;
    *(uint8_t*)0x7fff001fed86 = t657;
    *(uint8_t*)0x7fff001fed85 = t658;
    *(uint8_t*)0x7fff001fed84 = t659;
    *(uint8_t*)0x7fff001fed83 = t660;
    *(uint8_t*)0x7fff001fed82 = t661;
    *(uint8_t*)0x7fff001fed81 = t662;
    *(uint64_t*)0x7fff001fed80 = v4124;

    // 0x1811adb71: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t663;
    *(uint8_t*)0x7fff001fed96 = t664;
    *(uint8_t*)0x7fff001fed95 = t665;
    *(uint8_t*)0x7fff001fed94 = t666;
    *(uint8_t*)0x7fff001fed93 = t667;
    *(uint8_t*)0x7fff001fed92 = t668;
    *(uint8_t*)0x7fff001fed91 = t669;
    *(uint64_t*)0x7fff001fed90 = v4137;

    // 0x1811adb80: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t670;
    *(uint8_t*)0x7fff001fed76 = t671;
    *(uint8_t*)0x7fff001fed75 = t672;
    *(uint8_t*)0x7fff001fed74 = t673;
    *(uint8_t*)0x7fff001fed73 = t674;
    *(uint8_t*)0x7fff001fed72 = t675;
    *(uint8_t*)0x7fff001fed71 = t676;
    *(uint64_t*)0x7fff001fed70 = v4150;

    // 0x1811adb8f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t677;
    *(uint8_t*)0x7fff001fed7e = t678;
    *(uint8_t*)0x7fff001fed7d = t679;
    *(uint8_t*)0x7fff001fed7c = t680;
    *(uint8_t*)0x7fff001fed7b = t681;
    *(uint8_t*)0x7fff001fed7a = t682;
    *(uint8_t*)0x7fff001fed79 = t683;
    *(uint64_t*)0x7fff001fed78 = v4163;

    // 0x1811adba6: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4178;

    // 0x1811adbbf: mov qword ptr [rsi + r11], rdx
    *(uint8_t*)0x7fff001ff02f = t684;
    *(uint8_t*)0x7fff001ff02e = t685;
    *(uint8_t*)0x7fff001ff02d = t686;
    *(uint8_t*)0x7fff001ff02c = t687;
    *(uint8_t*)0x7fff001ff02b = t688;
    *(uint8_t*)0x7fff001ff02a = t689;
    *(uint8_t*)0x7fff001ff029 = t690;
    *(uint64_t*)0x7fff001ff028 = v4193;

    // 0x1811adbf4: cmp esi, eax
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x1811adc07: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0xc0;

    // 0x1811adc33: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4365;

    // 0x1811adceb: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t691;
    *(uint8_t*)0x7fff001fed9e = t692;
    *(uint8_t*)0x7fff001fed9d = t693;
    *(uint8_t*)0x7fff001fed9c = t694;
    *(uint8_t*)0x7fff001fed9b = t695;
    *(uint8_t*)0x7fff001fed9a = t696;
    *(uint8_t*)0x7fff001fed99 = t697;
    *(uint64_t*)0x7fff001fed98 = v4382;

    // 0x1811add64: cmp r10, rcx
    *(bytes<0>*)<sym> = t698;

    // 0x1811add6a: and eax, ebx
    *(bytes<0>*)<sym> = t699;

    // 0x1811add78: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x1811addae: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4822;

    // 0x1811addb6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4835;

    // 0x1811addfb: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4906;

    // 0x1811ade0a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t700;
    *(uint8_t*)0x7fff001fedf6 = t701;
    *(uint8_t*)0x7fff001fedf5 = t702;
    *(uint8_t*)0x7fff001fedf4 = t703;
    *(uint8_t*)0x7fff001fedf3 = t704;
    *(uint8_t*)0x7fff001fedf2 = t705;
    *(uint8_t*)0x7fff001fedf1 = t706;
    *(uint64_t*)0x7fff001fedf0 = v4935;

    // 0x1811ade7f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5061;

    // 0x1811adeb5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t707;
    *(uint8_t*)0x7fff001fee06 = t708;
    *(uint8_t*)0x7fff001fee05 = t709;
    *(uint8_t*)0x7fff001fee04 = t710;
    *(uint8_t*)0x7fff001fee03 = t711;
    *(uint8_t*)0x7fff001fee02 = t712;
    *(uint8_t*)0x7fff001fee01 = t713;
    *(uint64_t*)0x7fff001fee00 = v5144;

    // 0x1811adf71: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = t707;
    *(uint8_t*)0x7fff001fee46 = t708;
    *(uint8_t*)0x7fff001fee45 = t709;
    *(uint8_t*)0x7fff001fee44 = t710;
    *(uint8_t*)0x7fff001fee43 = t711;
    *(uint8_t*)0x7fff001fee42 = t712;
    *(uint8_t*)0x7fff001fee41 = t713;
    *(uint64_t*)0x7fff001fee40 = v5144;

    // 0x1811adf74: mov qword ptr [r11 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t714;
    *(uint8_t*)0x7fff001fee7e = t715;
    *(uint8_t*)0x7fff001fee7d = t716;
    *(uint8_t*)0x7fff001fee7c = t717;
    *(uint8_t*)0x7fff001fee7b = t718;
    *(uint8_t*)0x7fff001fee7a = t719;
    *(uint8_t*)0x7fff001fee79 = t720;
    *(uint64_t*)0x7fff001fee78 = v5349;

    // 0x1811adfa7: mov qword ptr [r11 + 0x78], rdi
    *(uint64_t*)0x7fff001feeb8 = v5438;

    // 0x1811adfd6: mov qword ptr [r11 + 0x80], rdx
    *(uint64_t*)0x7fff001feec0 = v5501;

    // 0x1811adfdd: mov qword ptr [r11 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t721;
    *(uint8_t*)0x7fff001feee6 = t722;
    *(uint8_t*)0x7fff001feee5 = t723;
    *(uint8_t*)0x7fff001feee4 = t724;
    *(uint8_t*)0x7fff001feee3 = t725;
    *(uint8_t*)0x7fff001feee2 = t726;
    *(uint8_t*)0x7fff001feee1 = t727;
    *(uint64_t*)0x7fff001feee0 = v5236;

    // 0x1811adfeb: mov qword ptr [r11 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t728;
    *(uint8_t*)0x7fff001feefe = t729;
    *(uint8_t*)0x7fff001feefd = t730;
    *(uint8_t*)0x7fff001feefc = t731;
    *(uint8_t*)0x7fff001feefb = t732;
    *(uint8_t*)0x7fff001feefa = t733;
    *(uint8_t*)0x7fff001feef9 = t734;
    *(uint64_t*)0x7fff001feef8 = v5531;

    // 0x1811ae010: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t735;
    *(uint8_t*)0x7fff001fef0e = t736;
    *(uint8_t*)0x7fff001fef0d = t737;
    *(uint8_t*)0x7fff001fef0c = t738;
    *(uint8_t*)0x7fff001fef0b = t739;
    *(uint8_t*)0x7fff001fef0a = t740;
    *(uint8_t*)0x7fff001fef09 = t741;
    *(uint64_t*)0x7fff001fef08 = v5564;

    // 0x1811ae02e: mov qword ptr [r11 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v5618;

    // 0x1811ae043: mov qword ptr [r11 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t742;
    *(uint8_t*)0x7fff001fef7e = t743;
    *(uint8_t*)0x7fff001fef7d = t744;
    *(uint8_t*)0x7fff001fef7c = t745;
    *(uint8_t*)0x7fff001fef7b = t746;
    *(uint8_t*)0x7fff001fef7a = t747;
    *(uint8_t*)0x7fff001fef79 = t748;
    *(uint64_t*)0x7fff001fef78 = v5651;

    // 0x1811ae0a1: imul r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t749;

    // 0x1811ae0bc: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t750;
    *(uint8_t*)0x7fff001fefb6 = t751;
    *(uint8_t*)0x7fff001fefb5 = t752;
    *(uint8_t*)0x7fff001fefb4 = t753;
    *(uint8_t*)0x7fff001fefb3 = t754;
    *(uint8_t*)0x7fff001fefb2 = t755;
    *(uint8_t*)0x7fff001fefb1 = t756;
    *(uint64_t*)0x7fff001fefb0 = v5787;

    // 0x1811ae0e4: mov qword ptr [r10 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v5832;

    // 0x1811ae120: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t757;
    *(uint8_t*)0x7fff001fefde = t758;
    *(uint8_t*)0x7fff001fefdd = t759;
    *(uint8_t*)0x7fff001fefdc = t760;
    *(uint8_t*)0x7fff001fefdb = t761;
    *(uint8_t*)0x7fff001fefda = t762;
    *(uint8_t*)0x7fff001fefd9 = t763;
    *(uint64_t*)0x7fff001fefd8 = v5899;

    // 0x1811ae14a: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5944;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t764;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t765;
    *(uint8_t*)0x7fff001fee4e = t766;
    *(uint8_t*)0x7fff001fee4d = t767;
    *(uint8_t*)0x7fff001fee4c = t768;
    *(uint8_t*)0x7fff001fee4b = t769;
    *(uint8_t*)0x7fff001fee4a = t770;
    *(uint8_t*)0x7fff001fee49 = t771;
    *(uint64_t*)0x7fff001fee48 = v6081;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v6159;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6255;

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
    *(uint8_t*)0x7fff001fee7f = t772;
    *(uint8_t*)0x7fff001fee7e = t773;
    *(uint8_t*)0x7fff001fee7d = t774;
    *(uint8_t*)0x7fff001fee7c = t775;
    *(uint8_t*)0x7fff001fee7b = t776;
    *(uint8_t*)0x7fff001fee7a = t777;
    *(uint8_t*)0x7fff001fee79 = t778;
    *(uint64_t*)0x7fff001fee78 = v6087;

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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6269;

    // 0x180390248: push rbx
    *(uint64_t*)0x7fff001fee20 = v6115;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6380;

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
    *(uint8_t*)0x7fff001feebf = t779;
    *(uint8_t*)0x7fff001feebe = t780;
    *(uint8_t*)0x7fff001feebd = t781;
    *(uint8_t*)0x7fff001feebc = t782;
    *(uint8_t*)0x7fff001feebb = t783;
    *(uint8_t*)0x7fff001feeba = t784;
    *(uint8_t*)0x7fff001feeb9 = t785;
    *(uint64_t*)0x7fff001feeb8 = v6185;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v6165;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6169;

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
    *(uint8_t*)0x7fff001feee7 = t786;
    *(uint8_t*)0x7fff001feee6 = t787;
    *(uint8_t*)0x7fff001feee5 = t788;
    *(uint8_t*)0x7fff001feee4 = t789;
    *(uint8_t*)0x7fff001feee3 = t790;
    *(uint8_t*)0x7fff001feee2 = t791;
    *(uint8_t*)0x7fff001feee1 = t792;
    *(uint64_t*)0x7fff001feee0 = v6103;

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
    *(uint8_t*)0x7fff001feeff = t793;
    *(uint8_t*)0x7fff001feefe = t794;
    *(uint8_t*)0x7fff001feefd = t795;
    *(uint8_t*)0x7fff001feefc = t796;
    *(uint8_t*)0x7fff001feefb = t797;
    *(uint8_t*)0x7fff001feefa = t798;
    *(uint8_t*)0x7fff001feef9 = t799;
    *(uint64_t*)0x7fff001feef8 = v6107;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v6396;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v6544;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v6195;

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
    *(uint64_t*)0x7fff001fef30 = v6393;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v6117;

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
    *(uint8_t*)0x7fff001fef67 = t800;
    *(uint8_t*)0x7fff001fef66 = t801;
    *(uint8_t*)0x7fff001fef65 = t802;
    *(uint8_t*)0x7fff001fef64 = t803;
    *(uint8_t*)0x7fff001fef63 = t804;
    *(uint8_t*)0x7fff001fef62 = t805;
    *(uint8_t*)0x7fff001fef61 = t806;
    *(uint64_t*)0x7fff001fef60 = v6123;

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
    *(uint8_t*)0x7fff001fef7f = t807;
    *(uint8_t*)0x7fff001fef7e = t808;
    *(uint8_t*)0x7fff001fef7d = t809;
    *(uint8_t*)0x7fff001fef7c = t810;
    *(uint8_t*)0x7fff001fef7b = t811;
    *(uint8_t*)0x7fff001fef7a = t812;
    *(uint8_t*)0x7fff001fef79 = t813;
    *(uint64_t*)0x7fff001fef78 = v6127;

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
    *(uint64_t*)0x7fff001fefb0 = v6557;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t814;
    *(uint8_t*)0x7fff001fefbe = t815;
    *(uint8_t*)0x7fff001fefbd = t816;
    *(uint8_t*)0x7fff001fefbc = t817;
    *(uint8_t*)0x7fff001fefbb = t818;
    *(uint8_t*)0x7fff001fefba = t819;
    *(uint8_t*)0x7fff001fefb9 = t820;
    *(uint64_t*)0x7fff001fefb8 = v6137;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6163;

    // 0x1803c7360: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6823;

    // 0x180a99466: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6856;

    // 0x180a99474: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6875;

    // 0x180a99489: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6890;

    // 0x180475dae: push rbp
    *(uint8_t*)0x7fff001fee37 = t814;
    *(uint8_t*)0x7fff001fee36 = t815;
    *(uint8_t*)0x7fff001fee35 = t816;
    *(uint8_t*)0x7fff001fee34 = t817;
    *(uint8_t*)0x7fff001fee33 = t818;
    *(uint8_t*)0x7fff001fee32 = t819;
    *(uint8_t*)0x7fff001fee31 = t820;
    *(uint64_t*)0x7fff001fee30 = v6137;

    // 0x180475db9: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v6819;

    // 0x180475de3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc49fe002a8884736;

    // 0x180475df8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe3c660b7d38a07cc;

    // 0x180475dfe: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v7016;

    // 0x180475e0c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe3c660b7d38a07cb;

    // 0x180475e22: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t821;
    *(uint8_t*)0x7fff001fedee = t822;
    *(uint8_t*)0x7fff001feded = t823;
    *(uint8_t*)0x7fff001fedec = t824;
    *(uint8_t*)0x7fff001fedeb = t825;
    *(uint8_t*)0x7fff001fedea = t826;
    *(uint8_t*)0x7fff001fede9 = t827;
    *(uint64_t*)0x7fff001fede8 = v7056;

    // 0x180475e42: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xc6;
    *(uint8_t*)0x7fff001fed26 = 0x83;
    *(uint8_t*)0x7fff001fed25 = 0x4d;
    *(uint8_t*)0x7fff001fed24 = 0x8e;
    *(uint8_t*)0x7fff001fed23 = 0xf;
    *(uint8_t*)0x7fff001fed22 = 0xf7;
    *(uint8_t*)0x7fff001fed21 = 0xf4;
    *(uint64_t*)0x7fff001fed20 = v7089;

    // 0x180475e4d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v7108;

    // 0x180475eb9: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t828;
    *(uint8_t*)0x7fff001fee1e = t829;
    *(uint8_t*)0x7fff001fee1d = t830;
    *(uint8_t*)0x7fff001fee1c = t831;
    *(uint8_t*)0x7fff001fee1b = t832;
    *(uint8_t*)0x7fff001fee1a = t833;
    *(uint8_t*)0x7fff001fee19 = t834;
    *(uint64_t*)0x7fff001fee18 = v7176;

    // 0x180475f05: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t835;
    *(uint8_t*)0x7fff001fedf6 = t836;
    *(uint8_t*)0x7fff001fedf5 = t837;
    *(uint8_t*)0x7fff001fedf4 = t838;
    *(uint8_t*)0x7fff001fedf3 = t839;
    *(uint8_t*)0x7fff001fedf2 = t840;
    *(uint8_t*)0x7fff001fedf1 = t841;
    *(uint64_t*)0x7fff001fedf0 = v7214;

    // 0x180475f1f: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t842;
    *(uint8_t*)0x7fff001fee2d = t842;

    // 0x180475f30: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t843;
    *(uint8_t*)0x7fff001fee2e = t843;

    // 0x180475f41: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t844;
    *(uint8_t*)0x7fff001fee2f = t844;

    // 0x180475fc1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t845;
    *(uint8_t*)0x7fff001fedce = t846;
    *(uint8_t*)0x7fff001fedcd = t847;
    *(uint8_t*)0x7fff001fedcc = t848;
    *(uint8_t*)0x7fff001fedcb = t849;
    *(uint8_t*)0x7fff001fedca = t850;
    *(uint8_t*)0x7fff001fedc9 = t851;
    *(uint64_t*)0x7fff001fedc8 = v7411;

    // 0x180475fe4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t852;
    *(uint8_t*)0x7fff001fed6e = t853;
    *(uint8_t*)0x7fff001fed6d = t854;
    *(uint8_t*)0x7fff001fed6c = t855;
    *(uint8_t*)0x7fff001fed6b = t856;
    *(uint8_t*)0x7fff001fed6a = t857;
    *(uint8_t*)0x7fff001fed69 = t858;
    *(uint64_t*)0x7fff001fed68 = v7500;

    // 0x180475ffb: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v7052;

    // 0x180476045: cmp r11, rcx
    *(bytes<0>*)<sym> = t859;

    // 0x180476059: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v7728;

    // 0x18047606b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7757;

    // 0x180476078: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v7772;

    // 0x18047608e: movzx eax, dl
    *(bytes<0>*)<sym> = t860;
    *(bytes<0>*)<sym> = t861;

    // 0x1804760c6: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t862;
    *(uint8_t*)0x7fff001fecae = t863;
    *(uint8_t*)0x7fff001fecad = t864;
    *(uint8_t*)0x7fff001fecac = t865;
    *(uint8_t*)0x7fff001fecab = t866;
    *(uint8_t*)0x7fff001fecaa = t867;
    *(uint8_t*)0x7fff001feca9 = t868;
    *(uint64_t*)0x7fff001feca8 = v7857;

    // 0x1804760e2: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7882;

    // 0x1804760f0: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v7897;

    // 0x18047612e: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x72e6d;

    // 0x180476131: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x80;

    // 0x18047614f: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180476176: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2db9f618edf23cad;

    // 0x180476189: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2db9f618edf23cae;

    // 0x1804761c9: cmp rdi, rsi
    *(bytes<0>*)<sym> = t869;

    // 0x1804761cc: adc r8d, 0
    *(bytes<0>*)<sym> = t870;

    // 0x1804761ee: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8213;

    // 0x1804761ff: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v6974;

    // 0x180476237: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8301;

    // 0x180476240: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v8320;

    // 0x18047624f: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x88;

    // 0x180476267: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180476284: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v8421;

    // 0x18047629c: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v8451;

    // 0x1804762ab: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x90;

    // 0x1804762bf: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804762d2: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v8548;

    // 0x1804762e3: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v8576;

    // 0x1804762f6: cmp edx, eax
    *(bytes<0>*)<sym> = 0x27d000;

    // 0x18047630c: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x72e6d;

    // 0x180476323: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v8682;

    // 0x180476334: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v8710;

    // 0x180476347: cmp edx, eax
    *(bytes<0>*)<sym> = 0x27d000;

    // 0x18047635d: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x72e6d;

    // 0x180476374: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v8816;

    // 0x180476385: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8844;

    // 0x180476395: cmp edx, eax
    *(bytes<0>*)<sym> = 0x27d000;

    // 0x1804763ab: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x72e6d;

    // 0x1804763cc: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8967;

    // 0x1804763dc: cmp edx, eax
    *(bytes<0>*)<sym> = 0x27d000;

    // 0x1804763f2: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x72e6d;

    // 0x18047640f: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v8093;

    // 0x18047641a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v9101;

    // 0x180476421: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0xe1;
    *(uint8_t*)0x7fff001fecce = 0x94;
    *(uint8_t*)0x7fff001feccd = 0x91;
    *(uint8_t*)0x7fff001feccc = 0xcb;
    *(uint8_t*)0x7fff001feccb = 0x9b;
    *(uint8_t*)0x7fff001fecca = 0x67;
    *(uint8_t*)0x7fff001fecc9 = 0xd0;
    *(uint64_t*)0x7fff001fecc8 = v8010;

    // 0x180476430: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xb8;

    // 0x180476444: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180476461: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x1e;
    *(uint8_t*)0x7fff001fed0e = 0x6b;
    *(uint8_t*)0x7fff001fed0d = 0xee;
    *(uint8_t*)0x7fff001fed0c = 0x33;
    *(uint8_t*)0x7fff001fed0b = 0x64;
    *(uint8_t*)0x7fff001fed0a = 0xb8;
    *(uint8_t*)0x7fff001fed09 = 0x1b;
    *(uint64_t*)0x7fff001fed08 = v9228;

    // 0x180476470: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xc0;

    // 0x180476483: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180476539: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t871;
    *(uint8_t*)0x7fff001fed16 = t872;
    *(uint8_t*)0x7fff001fed15 = t873;
    *(uint8_t*)0x7fff001fed14 = t874;
    *(uint8_t*)0x7fff001fed13 = t875;
    *(uint8_t*)0x7fff001fed12 = t876;
    *(uint8_t*)0x7fff001fed11 = t877;
    *(uint64_t*)0x7fff001fed10 = v9501;

    // 0x1804765c3: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x1e;
    *(uint8_t*)0x7fff001fed1e = 0x6b;
    *(uint8_t*)0x7fff001fed1d = 0xee;
    *(uint8_t*)0x7fff001fed1c = 0x33;
    *(uint8_t*)0x7fff001fed1b = 0x64;
    *(uint8_t*)0x7fff001fed1a = 0xb8;
    *(uint8_t*)0x7fff001fed19 = 0x1b;
    *(uint64_t*)0x7fff001fed18 = v9662;

    // 0x180476616: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v9743;

    // 0x180476621: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v9756;

    // 0x18047662f: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t878;
    *(uint8_t*)0x7fff001fecee = t879;
    *(uint8_t*)0x7fff001feced = t880;
    *(uint8_t*)0x7fff001fecec = t881;
    *(uint8_t*)0x7fff001feceb = t882;
    *(uint8_t*)0x7fff001fecea = t883;
    *(uint8_t*)0x7fff001fece9 = t884;
    *(uint64_t*)0x7fff001fece8 = v9769;

    // 0x18047663d: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t885;
    *(uint8_t*)0x7fff001fecfe = t886;
    *(uint8_t*)0x7fff001fecfd = t887;
    *(uint8_t*)0x7fff001fecfc = t888;
    *(uint8_t*)0x7fff001fecfb = t889;
    *(uint8_t*)0x7fff001fecfa = t890;
    *(uint8_t*)0x7fff001fecf9 = t891;
    *(uint64_t*)0x7fff001fecf8 = v9782;

    // 0x18047664b: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9795;

    // 0x180476659: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v9808;

    // 0x180476667: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t892;
    *(uint8_t*)0x7fff001fee16 = t893;
    *(uint8_t*)0x7fff001fee15 = t894;
    *(uint8_t*)0x7fff001fee14 = t895;
    *(uint8_t*)0x7fff001fee13 = t896;
    *(uint8_t*)0x7fff001fee12 = t897;
    *(uint8_t*)0x7fff001fee11 = t898;
    *(uint64_t*)0x7fff001fee10 = v9821;

    // 0x180476672: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t899;
    *(uint8_t*)0x7fff001fee26 = t900;
    *(uint8_t*)0x7fff001fee25 = t901;
    *(uint8_t*)0x7fff001fee24 = t902;
    *(uint8_t*)0x7fff001fee23 = t903;
    *(uint8_t*)0x7fff001fee22 = t904;
    *(uint8_t*)0x7fff001fee21 = t905;
    *(uint64_t*)0x7fff001fee20 = v9834;

    // 0x18047667d: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v9847;

    // 0x18047668b: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v9860;

    // 0x180476699: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x2e;
    *(uint8_t*)0x7fff001fecf6 = 0x7e;
    *(uint8_t*)0x7fff001fecf5 = 0x2;
    *(uint8_t*)0x7fff001fecf4 = 0xd6;
    *(uint8_t*)0x7fff001fecf3 = 0x44;
    *(uint8_t*)0x7fff001fecf2 = 0xf1;
    *(uint8_t*)0x7fff001fecf1 = 0x5d;
    *(uint64_t*)0x7fff001fecf0 = v9873;

    // 0x1804766a4: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0xff;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint8_t*)0x7fff001fec98 = 0xff;
    *(uint128_t*)0x7fff001fec90 = 0xffffffffffffffffc6834d8e0ff7f4de;

    // 0x1804766b7: mov qword ptr [r14 + rcx], r8
    *(uint8_t*)0x7fff001fec97 = 0xb2;
    *(uint8_t*)0x7fff001fec96 = 0xa4;
    *(uint8_t*)0x7fff001fec95 = 0xb2;
    *(uint8_t*)0x7fff001fec94 = 0x42;
    *(uint8_t*)0x7fff001fec93 = 0x49;
    *(uint8_t*)0x7fff001fec92 = 0x82;
    *(uint8_t*)0x7fff001fec91 = 0xd7;
    *(uint64_t*)0x7fff001fec90 = v9909;

    // 0x1804766d1: cmp r10, rcx
    *(bytes<0>*)<sym> = t906;

    // 0x1804766e6: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xb2;
    *(uint8_t*)0x7fff001fece6 = 0xa4;
    *(uint8_t*)0x7fff001fece5 = 0xb2;
    *(uint8_t*)0x7fff001fece4 = 0x42;
    *(uint8_t*)0x7fff001fece3 = 0x49;
    *(uint8_t*)0x7fff001fece2 = 0x82;
    *(uint8_t*)0x7fff001fece1 = 0xd7;
    *(uint64_t*)0x7fff001fece0 = v9963;

    // 0x1804766ff: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v9980;

    // 0x180476718: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xb2;
    *(uint8_t*)0x7fff001fed06 = 0xa4;
    *(uint8_t*)0x7fff001fed05 = 0xb2;
    *(uint8_t*)0x7fff001fed04 = 0x42;
    *(uint8_t*)0x7fff001fed03 = 0x49;
    *(uint8_t*)0x7fff001fed02 = 0x82;
    *(uint8_t*)0x7fff001fed01 = 0xd7;
    *(uint64_t*)0x7fff001fed00 = v9997;

    // 0x18047672e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10014;

    // 0x18047673d: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v10029;

    // 0x18047674c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v10044;

    // 0x18047675e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10059;

    // 0x18047676d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v10074;

    // 0x180476785: and edx, r9d
    *(bytes<0>*)<sym> = t907;

    // 0x1804767f9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v10213;

    // 0x180476822: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xecc7b1a15c4b626b;

    // 0x180476869: cmp r9, rax
    *(bytes<0>*)<sym> = 0x16c811010b73d43a;

    // 0x180476872: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v10351;

    // 0x1804768bd: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe6189c292c2cb5dd;

    // 0x1804768c3: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18047690e: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t908;
    *(uint8_t*)0x7fff001fedbe = t909;
    *(uint8_t*)0x7fff001fedbd = t910;
    *(uint8_t*)0x7fff001fedbc = t911;
    *(uint8_t*)0x7fff001fedbb = t912;
    *(uint8_t*)0x7fff001fedba = t913;
    *(uint8_t*)0x7fff001fedb9 = t914;
    *(uint64_t*)0x7fff001fedb8 = v10532;

    // 0x180476956: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t915;
    *(uint8_t*)0x7fff001fedae = t916;
    *(uint8_t*)0x7fff001fedad = t917;
    *(uint8_t*)0x7fff001fedac = t918;
    *(uint8_t*)0x7fff001fedab = t919;
    *(uint8_t*)0x7fff001fedaa = t920;
    *(uint8_t*)0x7fff001feda9 = t921;
    *(uint64_t*)0x7fff001feda8 = v10622;

    // 0x180476964: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10642;

    // 0x180476989: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10693;

    // 0x1804769d9: movzx ecx, r9b
    *(bytes<0>*)<sym> = t922;
    *(bytes<0>*)<sym> = t923;

    // 0x180476a56: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t924;
    *(uint8_t*)0x7fff001fed6e = t925;
    *(uint8_t*)0x7fff001fed6d = t926;
    *(uint8_t*)0x7fff001fed6c = t927;
    *(uint8_t*)0x7fff001fed6b = t928;
    *(uint8_t*)0x7fff001fed6a = t929;
    *(uint8_t*)0x7fff001fed69 = t930;
    *(uint64_t*)0x7fff001fed68 = v10945;

    // 0x180476a78: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v10809;

    // 0x180476abd: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = t931;
    *(uint8_t*)0x7fff001fee46 = t932;
    *(uint8_t*)0x7fff001fee45 = t933;
    *(uint8_t*)0x7fff001fee44 = t934;
    *(uint8_t*)0x7fff001fee43 = t935;
    *(uint8_t*)0x7fff001fee42 = t936;
    *(uint8_t*)0x7fff001fee41 = t937;
    *(uint64_t*)0x7fff001fee40 = v10953;

    // 0x180476ac1: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t938;
    *(uint8_t*)0x7fff001fee4e = t939;
    *(uint8_t*)0x7fff001fee4d = t940;
    *(uint8_t*)0x7fff001fee4c = t941;
    *(uint8_t*)0x7fff001fee4b = t942;
    *(uint8_t*)0x7fff001fee4a = t943;
    *(uint8_t*)0x7fff001fee49 = t944;
    *(uint64_t*)0x7fff001fee48 = v11078;

    // 0x180476acc: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t945;
    *(uint8_t*)0x7fff001feebe = t946;
    *(uint8_t*)0x7fff001feebd = t947;
    *(uint8_t*)0x7fff001feebc = t948;
    *(uint8_t*)0x7fff001feebb = t949;
    *(uint8_t*)0x7fff001feeba = t950;
    *(uint8_t*)0x7fff001feeb9 = t951;
    *(uint64_t*)0x7fff001feeb8 = v11110;

    // 0x180476ad7: mov qword ptr [r13 + 0x80], rcx
    *(uint64_t*)0x7fff001feec0 = v11123;

    // 0x180476afd: mov qword ptr [r13 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t952;
    *(uint8_t*)0x7fff001feee6 = t953;
    *(uint8_t*)0x7fff001feee5 = t954;
    *(uint8_t*)0x7fff001feee4 = t955;
    *(uint8_t*)0x7fff001feee3 = t956;
    *(uint8_t*)0x7fff001feee2 = t957;
    *(uint8_t*)0x7fff001feee1 = t958;
    *(uint64_t*)0x7fff001feee0 = v11154;

    // 0x180476b0a: mov qword ptr [r13 + 0xb8], rsi
    *(uint64_t*)0x7fff001feef8 = v11181;

    // 0x180476b69: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v11267;

    // 0x180476b7e: mov qword ptr [r13 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v11309;

    // 0x180476b9d: mov qword ptr [r13 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v11344;

    // 0x180476bbc: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v11379;

    // 0x180476bd8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t959;
    *(uint8_t*)0x7fff001fee16 = t960;
    *(uint8_t*)0x7fff001fee15 = t961;
    *(uint8_t*)0x7fff001fee14 = t962;
    *(uint8_t*)0x7fff001fee13 = t963;
    *(uint8_t*)0x7fff001fee12 = t964;
    *(uint8_t*)0x7fff001fee11 = t965;
    *(uint64_t*)0x7fff001fee10 = v11414;

    // 0x180476bf1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t966;
    *(uint8_t*)0x7fff001fedce = t967;
    *(uint8_t*)0x7fff001fedcd = t968;
    *(uint8_t*)0x7fff001fedcc = t969;
    *(uint8_t*)0x7fff001fedcb = t970;
    *(uint8_t*)0x7fff001fedca = t971;
    *(uint8_t*)0x7fff001fedc9 = t972;
    *(uint64_t*)0x7fff001fedc8 = v11449;

    // 0x180476c0a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t973;
    *(uint8_t*)0x7fff001fee26 = t974;
    *(uint8_t*)0x7fff001fee25 = t975;
    *(uint8_t*)0x7fff001fee24 = t976;
    *(uint8_t*)0x7fff001fee23 = t977;
    *(uint8_t*)0x7fff001fee22 = t978;
    *(uint8_t*)0x7fff001fee21 = t979;
    *(uint64_t*)0x7fff001fee20 = v11484;

    // 0x180476cae: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v11635;

    // 0x180476d1f: mov qword ptr [rdi + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t980;
    *(uint8_t*)0x7fff001fef66 = t981;
    *(uint8_t*)0x7fff001fef65 = t982;
    *(uint8_t*)0x7fff001fef64 = t983;
    *(uint8_t*)0x7fff001fef63 = t984;
    *(uint8_t*)0x7fff001fef62 = t985;
    *(uint8_t*)0x7fff001fef61 = t986;
    *(uint64_t*)0x7fff001fef60 = v11784;

    // 0x180476d3d: movzx r10d, al
    *(bytes<0>*)<sym> = t987;
    *(bytes<0>*)<sym> = t988;

    // 0x180476dc6: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t989;
    *(uint8_t*)0x7fff001fef7e = t990;
    *(uint8_t*)0x7fff001fef7d = t991;
    *(uint8_t*)0x7fff001fef7c = t992;
    *(uint8_t*)0x7fff001fef7b = t993;
    *(uint8_t*)0x7fff001fef7a = t994;
    *(uint8_t*)0x7fff001fef79 = t995;
    *(uint64_t*)0x7fff001fef78 = v11999;

    // 0x180476dd8: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t996;
    *(uint8_t*)0x7fff001fefbe = t997;
    *(uint8_t*)0x7fff001fefbd = t998;
    *(uint8_t*)0x7fff001fefbc = t999;
    *(uint8_t*)0x7fff001fefbb = t1000;
    *(uint8_t*)0x7fff001fefba = t1001;
    *(uint8_t*)0x7fff001fefb9 = t1002;
    *(uint64_t*)0x7fff001fefb8 = v12028;

    // 0x180476dee: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12049;

    // 0x180476df6: mov qword ptr [r12 + 0x188], r13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v12057;

    // 0x180476e42: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12141;

    // 0x180476e9f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12241;

    // 0x180476ebf: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t1003;
    *(uint8_t*)0x7fff001fefee = t1004;
    *(uint8_t*)0x7fff001fefed = t1005;
    *(uint8_t*)0x7fff001fefec = t1006;
    *(uint8_t*)0x7fff001fefeb = t1007;
    *(uint8_t*)0x7fff001fefea = t1008;
    *(uint8_t*)0x7fff001fefe9 = t1009;
    *(uint64_t*)0x7fff001fefe8 = v12272;

    // 0x1811ad713: push rbp
    *(uint8_t*)0x7fff001fee37 = t1010;
    *(uint8_t*)0x7fff001fee36 = t1011;
    *(uint8_t*)0x7fff001fee35 = t1012;
    *(uint8_t*)0x7fff001fee34 = t1013;
    *(uint8_t*)0x7fff001fee33 = t1014;
    *(uint8_t*)0x7fff001fee32 = t1015;
    *(uint8_t*)0x7fff001fee31 = t1016;
    *(uint64_t*)0x7fff001fee30 = v12429;

    // 0x1811ad726: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v12456;

    // 0x1811ad754: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3c04ea9c856db9d5;

    // 0x1811ad768: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3c04ea9c856db9d6;

    // 0x1811ad76f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v12513;

    // 0x1811ad799: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v12560;

    // 0x1811ad7b1: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t1017;
    *(uint8_t*)0x7fff001fed3e = t1018;
    *(uint8_t*)0x7fff001fed3d = t1019;
    *(uint8_t*)0x7fff001fed3c = t1020;
    *(uint8_t*)0x7fff001fed3b = t1021;
    *(uint8_t*)0x7fff001fed3a = t1022;
    *(uint8_t*)0x7fff001fed39 = t1023;
    *(uint64_t*)0x7fff001fed38 = v12469;

    // 0x1811ad7c6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ad7ce: adc edi, eax
    *(bytes<0>*)<sym> = t1024;

    // 0x1811ad7d7: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t1025;
    *(uint8_t*)0x7fff001fedde = t1026;
    *(uint8_t*)0x7fff001feddd = t1027;
    *(uint8_t*)0x7fff001feddc = t1028;
    *(uint8_t*)0x7fff001feddb = t1029;
    *(uint8_t*)0x7fff001fedda = t1030;
    *(uint8_t*)0x7fff001fedd9 = t1031;
    *(uint64_t*)0x7fff001fedd8 = v12652;

    // 0x1811ad7e5: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd1bdc4d24bf35db0;

    // 0x1811ad85a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t1032;
    *(uint8_t*)0x7fff001fee26 = t1033;
    *(uint8_t*)0x7fff001fee25 = t1034;
    *(uint8_t*)0x7fff001fee24 = t1035;
    *(uint8_t*)0x7fff001fee23 = t1036;
    *(uint8_t*)0x7fff001fee22 = t1037;
    *(uint8_t*)0x7fff001fee21 = t1038;
    *(uint64_t*)0x7fff001fee20 = v12797;

    // 0x1811ad86e: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t1039;
    *(uint8_t*)0x7fff001fedee = t1040;
    *(uint8_t*)0x7fff001feded = t1041;
    *(uint8_t*)0x7fff001fedec = t1042;
    *(uint8_t*)0x7fff001fedeb = t1043;
    *(uint8_t*)0x7fff001fedea = t1044;
    *(uint8_t*)0x7fff001fede9 = t1045;
    *(uint64_t*)0x7fff001fede8 = v12739;

    // 0x1811ad894: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t1046;
    *(uint8_t*)0x7fff001fedfe = t1047;
    *(uint8_t*)0x7fff001fedfd = t1048;
    *(uint8_t*)0x7fff001fedfc = t1049;
    *(uint8_t*)0x7fff001fedfb = t1050;
    *(uint8_t*)0x7fff001fedfa = t1051;
    *(uint8_t*)0x7fff001fedf9 = t1052;
    *(uint64_t*)0x7fff001fedf8 = v12731;

    // 0x1811ad8cd: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t1053;
    *(uint8_t*)0x7fff001fedb6 = t1054;
    *(uint8_t*)0x7fff001fedb5 = t1055;
    *(uint8_t*)0x7fff001fedb4 = t1056;
    *(uint8_t*)0x7fff001fedb3 = t1057;
    *(uint8_t*)0x7fff001fedb2 = t1058;
    *(uint8_t*)0x7fff001fedb1 = t1059;
    *(uint64_t*)0x7fff001fedb0 = v12941;

    // 0x1811ad90d: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t1060;
    *(uint8_t*)0x7fff001fee16 = t1061;
    *(uint8_t*)0x7fff001fee15 = t1062;
    *(uint8_t*)0x7fff001fee14 = t1063;
    *(uint8_t*)0x7fff001fee13 = t1064;
    *(uint8_t*)0x7fff001fee12 = t1065;
    *(uint8_t*)0x7fff001fee11 = t1066;
    *(uint64_t*)0x7fff001fee10 = v13019;

    // 0x1811ad957: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12526;

    // 0x1811ad98a: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v13106;

    // 0x1811ad9a4: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x7a;
    *(uint8_t*)0x7fff001fede6 = 0x6e;
    *(uint8_t*)0x7fff001fede5 = 0x7;
    *(uint8_t*)0x7fff001fede4 = 0x6d;
    *(uint8_t*)0x7fff001fede3 = 0x7a;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xb8;
    *(uint64_t*)0x7fff001fede0 = v12471;

    // 0x1811ad9ea: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe6f9be42f8c8b14a;

    // 0x1811ad9fb: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13323;

    // 0x1811ada02: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13341;

    // 0x1811ada12: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13356;

    // 0x1811ada26: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xea;
    *(uint8_t*)0x7fff001fed4e = 0x48;
    *(uint8_t*)0x7fff001fed4d = 0xfe;
    *(uint8_t*)0x7fff001fed4c = 0xf3;
    *(uint8_t*)0x7fff001fed4b = 0xa2;
    *(uint8_t*)0x7fff001fed4a = 0xef;
    *(uint8_t*)0x7fff001fed49 = 0x9c;
    *(uint64_t*)0x7fff001fed48 = v13378;

    // 0x1811ada3a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xb3;
    *(uint8_t*)0x7fff001fedae = 0xe1;
    *(uint8_t*)0x7fff001fedad = 0x71;
    *(uint8_t*)0x7fff001fedac = 0x12;
    *(uint8_t*)0x7fff001fedab = 0x38;
    *(uint8_t*)0x7fff001fedaa = 0xad;
    *(uint8_t*)0x7fff001feda9 = 0x5;
    *(uint64_t*)0x7fff001feda8 = v13398;

    // 0x1811ada4c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xb3;
    *(uint8_t*)0x7fff001fed56 = 0xe1;
    *(uint8_t*)0x7fff001fed55 = 0x71;
    *(uint8_t*)0x7fff001fed54 = 0x12;
    *(uint8_t*)0x7fff001fed53 = 0x38;
    *(uint8_t*)0x7fff001fed52 = 0xad;
    *(uint8_t*)0x7fff001fed51 = 0x5;
    *(uint64_t*)0x7fff001fed50 = v13419;

    // 0x1811ada5c: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x92;

    // 0x1811ada72: movzx eax, al
    *(bytes<0>*)<sym> = t1067;
    *(bytes<0>*)<sym> = t1068;

    // 0x1811ada9c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v13512;

    // 0x1811adac6: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfe325117;

    // 0x1811adae4: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1811adb20: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v13527;

    // 0x1811adb2a: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xfe32511f;

    // 0x1811adb3f: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1811adb4d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t1069;
    *(uint8_t*)0x7fff001fee1e = t1070;
    *(uint8_t*)0x7fff001fee1d = t1071;
    *(uint8_t*)0x7fff001fee1c = t1072;
    *(uint8_t*)0x7fff001fee1b = t1073;
    *(uint8_t*)0x7fff001fee1a = t1074;
    *(uint8_t*)0x7fff001fee19 = t1075;
    *(uint64_t*)0x7fff001fee18 = v13762;

    // 0x1811adb56: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t1076;
    *(uint8_t*)0x7fff001fed8e = t1077;
    *(uint8_t*)0x7fff001fed8d = t1078;
    *(uint8_t*)0x7fff001fed8c = t1079;
    *(uint8_t*)0x7fff001fed8b = t1080;
    *(uint8_t*)0x7fff001fed8a = t1081;
    *(uint8_t*)0x7fff001fed89 = t1082;
    *(uint64_t*)0x7fff001fed88 = v13775;

    // 0x1811adb62: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t1083;
    *(uint8_t*)0x7fff001fed86 = t1084;
    *(uint8_t*)0x7fff001fed85 = t1085;
    *(uint8_t*)0x7fff001fed84 = t1086;
    *(uint8_t*)0x7fff001fed83 = t1087;
    *(uint8_t*)0x7fff001fed82 = t1088;
    *(uint8_t*)0x7fff001fed81 = t1089;
    *(uint64_t*)0x7fff001fed80 = v13788;

    // 0x1811adb71: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t1090;
    *(uint8_t*)0x7fff001fed96 = t1091;
    *(uint8_t*)0x7fff001fed95 = t1092;
    *(uint8_t*)0x7fff001fed94 = t1093;
    *(uint8_t*)0x7fff001fed93 = t1094;
    *(uint8_t*)0x7fff001fed92 = t1095;
    *(uint8_t*)0x7fff001fed91 = t1096;
    *(uint64_t*)0x7fff001fed90 = v13801;

    // 0x1811adb80: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x80;
    *(uint8_t*)0x7fff001fed72 = 0x29;
    *(uint8_t*)0x7fff001fed71 = 0x26;
    *(uint64_t*)0x7fff001fed70 = v13814;

    // 0x1811adb8f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13827;

    // 0x1811adba6: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x80;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13842;

    // 0x1811adbbf: mov qword ptr [rsi + r11], rdx
    *(uint8_t*)0x7fff001fedc7 = t1097;
    *(uint8_t*)0x7fff001fedc6 = t1098;
    *(uint8_t*)0x7fff001fedc5 = t1099;
    *(uint8_t*)0x7fff001fedc4 = t1100;
    *(uint8_t*)0x7fff001fedc3 = t1101;
    *(uint8_t*)0x7fff001fedc2 = t1102;
    *(uint8_t*)0x7fff001fedc1 = t1103;
    *(uint64_t*)0x7fff001fedc0 = v13857;

    // 0x1811adbf4: cmp esi, eax
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x1811adc07: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0xc0;

    // 0x1811adc33: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14029;

    // 0x1811adceb: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t1104;
    *(uint8_t*)0x7fff001fed9e = t1105;
    *(uint8_t*)0x7fff001fed9d = t1106;
    *(uint8_t*)0x7fff001fed9c = t1107;
    *(uint8_t*)0x7fff001fed9b = t1108;
    *(uint8_t*)0x7fff001fed9a = t1109;
    *(uint8_t*)0x7fff001fed99 = t1110;
    *(uint64_t*)0x7fff001fed98 = v14046;

    // 0x1811add64: cmp r10, rcx
    *(bytes<0>*)<sym> = t1111;

    // 0x1811add6a: and eax, ebx
    *(bytes<0>*)<sym> = t1112;

    // 0x1811add78: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v11997;

    // 0x1811addae: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14486;

    // 0x1811addb6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14499;

    // 0x1811addf8: and r11d, edi
    *(bytes<0>*)<sym> = t1113;

    // 0x1811addfb: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t1114;
    *(uint8_t*)0x7fff001fedee = t1115;
    *(uint8_t*)0x7fff001feded = t1116;
    *(uint8_t*)0x7fff001fedec = t1117;
    *(uint8_t*)0x7fff001fedeb = t1118;
    *(uint8_t*)0x7fff001fedea = t1119;
    *(uint8_t*)0x7fff001fede9 = t1120;
    *(uint64_t*)0x7fff001fede8 = v14571;

    // 0x1811ade0a: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t1121;
    *(uint8_t*)0x7fff001fedf6 = t1122;
    *(uint8_t*)0x7fff001fedf5 = t1123;
    *(uint8_t*)0x7fff001fedf4 = t1124;
    *(uint8_t*)0x7fff001fedf3 = t1125;
    *(uint8_t*)0x7fff001fedf2 = t1126;
    *(uint8_t*)0x7fff001fedf1 = t1127;
    *(uint64_t*)0x7fff001fedf0 = v14600;

    // 0x1811ade7f: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x51;
    *(uint8_t*)0x7fff001fedfe = 0x71;
    *(uint8_t*)0x7fff001fedfd = 0xa4;
    *(uint8_t*)0x7fff001fedfc = 0x1b;
    *(uint8_t*)0x7fff001fedfb = 0xc;
    *(uint8_t*)0x7fff001fedfa = 0xa1;
    *(uint8_t*)0x7fff001fedf9 = 0xcd;
    *(uint64_t*)0x7fff001fedf8 = v14726;

    // 0x1811adeb5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t1128;
    *(uint8_t*)0x7fff001fee06 = t1129;
    *(uint8_t*)0x7fff001fee05 = t1130;
    *(uint8_t*)0x7fff001fee04 = t1131;
    *(uint8_t*)0x7fff001fee03 = t1132;
    *(uint8_t*)0x7fff001fee02 = t1133;
    *(uint8_t*)0x7fff001fee01 = t1134;
    *(uint64_t*)0x7fff001fee00 = v14809;

    // 0x1811adf71: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = t1128;
    *(uint8_t*)0x7fff001fee46 = t1129;
    *(uint8_t*)0x7fff001fee45 = t1130;
    *(uint8_t*)0x7fff001fee44 = t1131;
    *(uint8_t*)0x7fff001fee43 = t1132;
    *(uint8_t*)0x7fff001fee42 = t1133;
    *(uint8_t*)0x7fff001fee41 = t1134;
    *(uint64_t*)0x7fff001fee40 = v14809;

    // 0x1811adf74: mov qword ptr [r11 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t1135;
    *(uint8_t*)0x7fff001fee7e = t1136;
    *(uint8_t*)0x7fff001fee7d = t1137;
    *(uint8_t*)0x7fff001fee7c = t1138;
    *(uint8_t*)0x7fff001fee7b = t1139;
    *(uint8_t*)0x7fff001fee7a = t1140;
    *(uint8_t*)0x7fff001fee79 = t1141;
    *(uint64_t*)0x7fff001fee78 = v15014;

    // 0x1811adfa7: mov qword ptr [r11 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t1142;
    *(uint8_t*)0x7fff001feebe = t1143;
    *(uint8_t*)0x7fff001feebd = t1144;
    *(uint8_t*)0x7fff001feebc = t1145;
    *(uint8_t*)0x7fff001feebb = t1146;
    *(uint8_t*)0x7fff001feeba = t1147;
    *(uint8_t*)0x7fff001feeb9 = t1148;
    *(uint64_t*)0x7fff001feeb8 = v15103;

    // 0x1811adfd6: mov qword ptr [r11 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v15166;

    // 0x1811adfdd: mov qword ptr [r11 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t1149;
    *(uint8_t*)0x7fff001feee6 = t1150;
    *(uint8_t*)0x7fff001feee5 = t1151;
    *(uint8_t*)0x7fff001feee4 = t1152;
    *(uint8_t*)0x7fff001feee3 = t1153;
    *(uint8_t*)0x7fff001feee2 = t1154;
    *(uint8_t*)0x7fff001feee1 = t1155;
    *(uint64_t*)0x7fff001feee0 = v14901;

    // 0x1811adfeb: mov qword ptr [r11 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v15196;

    // 0x1811ae010: mov qword ptr [r11 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x26;
    *(uint64_t*)0x7fff001fef08 = v15229;

    // 0x1811ae02e: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v15283;

    // 0x1811ae043: mov qword ptr [r11 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t1156;
    *(uint8_t*)0x7fff001fef7e = t1157;
    *(uint8_t*)0x7fff001fef7d = t1158;
    *(uint8_t*)0x7fff001fef7c = t1159;
    *(uint8_t*)0x7fff001fef7b = t1160;
    *(uint8_t*)0x7fff001fef7a = t1161;
    *(uint8_t*)0x7fff001fef79 = t1162;
    *(uint64_t*)0x7fff001fef78 = v15316;

    // 0x1811ae0a1: imul r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t1163;

    // 0x1811ae0bc: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t1164;
    *(uint8_t*)0x7fff001fefb6 = t1165;
    *(uint8_t*)0x7fff001fefb5 = t1166;
    *(uint8_t*)0x7fff001fefb4 = t1167;
    *(uint8_t*)0x7fff001fefb3 = t1168;
    *(uint8_t*)0x7fff001fefb2 = t1169;
    *(uint8_t*)0x7fff001fefb1 = t1170;
    *(uint64_t*)0x7fff001fefb0 = v15452;

    // 0x1811ae0e4: mov qword ptr [r10 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v15497;

    // 0x1811ae120: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1171;
    *(uint8_t*)0x7fff001fefde = t1172;
    *(uint8_t*)0x7fff001fefdd = t1173;
    *(uint8_t*)0x7fff001fefdc = t1174;
    *(uint8_t*)0x7fff001fefdb = t1175;
    *(uint8_t*)0x7fff001fefda = t1176;
    *(uint8_t*)0x7fff001fefd9 = t1177;
    *(uint64_t*)0x7fff001fefd8 = v15564;

    // 0x1811ae14a: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1178;
    *(uint8_t*)0x7fff001fefe6 = t1179;
    *(uint8_t*)0x7fff001fefe5 = t1180;
    *(uint8_t*)0x7fff001fefe4 = t1181;
    *(uint8_t*)0x7fff001fefe3 = t1182;
    *(uint8_t*)0x7fff001fefe2 = t1183;
    *(uint8_t*)0x7fff001fefe1 = t1184;
    *(uint64_t*)0x7fff001fefe0 = v15609;

    // 0x1803f55d5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x1803f55da;

    // 0x1803f55e2: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x1803f55e7;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t1185;
    *(uint8_t*)0x7fff001feff6 = t1186;
    *(uint8_t*)0x7fff001feff5 = t1187;
    *(uint8_t*)0x7fff001feff4 = t1188;
    *(uint8_t*)0x7fff001feff3 = t1189;
    *(uint8_t*)0x7fff001feff2 = t1190;
    *(uint8_t*)0x7fff001feff1 = t1191;
    *(uint64_t*)0x7fff001feff0 = v15788;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t1192;
    *(uint8_t*)0x7fff001fefee = t1193;
    *(uint8_t*)0x7fff001fefed = t1194;
    *(uint8_t*)0x7fff001fefec = t1195;
    *(uint8_t*)0x7fff001fefeb = t1196;
    *(uint8_t*)0x7fff001fefea = t1197;
    *(uint8_t*)0x7fff001fefe9 = t1198;
    *(uint64_t*)0x7fff001fefe8 = v15746;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v15780;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t1199;
```
