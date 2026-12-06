# Devirtualized pseudocode — chain driver_140487f6f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140487f6f` |
| seed | `0x9da89cd8c5cc6680` |
| insns_emulated | `4000` |
| expected_insns | `1536` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1427678e5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3484 |
| raw mem_writes | 3724 |
| stmts after lifting | 7208 |
| constant-only writes before fold | 4954 |
| constant-only writes after fold  | 4954 |
| byte-stores coalesced | 404 |
| stmts killed by DCE | 3410 |
| CSE duplicate RHS avoided | 44 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x1ff080
   rcx = 0xc
   rdx = 0xd74ce6160ddabeed
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fea00
   rip = 0x1427678ef
```

## CSE common sub-expressions

```
    t1 = (v3767 ^ v3763)
    t2 = (v3769 * v3763)
    t3 = (v3780 >> 0x3c)
    t4 = (v3789 >> 0x20)
    t5 = (v3791 >> (zext<64>(extract<7:0>(v3782)) & 0x3f))
    t6 = (v3798 ^ v3776)
    t7 = (v3814 ^ v3812)
    t8 = (v3818 * v3812)
    t9 = (v3829 >> 0x3c)
   t10 = (v3838 >> 0x20)
   t11 = (v3840 >> (zext<64>(extract<7:0>(v3831)) & 0x3f))
   t12 = (v3805 * v3763)
   t13 = (v3847 ^ v3825)
   t14 = (v3858 * v3812)
   t15 = (v3865 ^ v3854)
   t16 = (v3878 ^ v3876)
   t17 = (v3880 * v3876)
   t18 = (v3891 >> 0x3c)
   t19 = (v3900 >> 0x20)
   t20 = (v3902 >> (zext<64>(extract<7:0>(v3893)) & 0x3f))
   t21 = (v3916 ^ v3869)
   t22 = (v3909 ^ v3887)
   t23 = (v3925 * v3876)
   t24 = (v3932 ^ v3854)
   t25 = (v3943 ^ v3936)
   t26 = (v3945 | v3918)
   t27 = concat(extract<63:8>(v4047), ((v4052 == 1) ? 0x1 : 0x0))
   t28 = (v4058 ^ v4056)
   t29 = (v4060 * v4056)
   t30 = (v4071 >> 0x3c)
   t31 = (v4080 >> 0x20)
   t32 = (v4082 >> (zext<64>(extract<7:0>(v4073)) & 0x3f))
   t33 = (v4089 ^ v4067)
   t34 = (v4096 * v4056)
   t35 = concat(0x0, (0x1 & ((v4052 == 1) ? 0x1 : 0x0)))
   t36 = (v4103 ^ v3854)
   t37 = concat(0x0, ((v4136 == 1) ? 0x1 : 0x0))
   t38 = (v4144 ^ v4142)
   t39 = (v4146 * v4142)
   t40 = (v4157 >> 0x3c)
   t41 = (v4166 >> 0x20)
   t42 = (v4168 >> (zext<64>(extract<7:0>(v4159)) & 0x3f))
   t43 = zext<?>(v4183)
   t44 = zext<?>(v4186)
   t45 = (v4175 ^ v4153)
   t46 = (v4205 * v4142)
   t47 = (v4212 ^ v3854)
   t48 = (v4223 + v4216)
   t49 = (v4225 + v4422)
   t50 = (v4430 * v4187)
   t51 = (v4422 - v4438)
   t52 = (v4472 + v4464)
   t53 = (v4464 + v4690)
   t54 = (v4718 + v4710)
   t55 = (v4755 + v4747)
   t56 = (v4769 ^ v4765)
   t57 = (v4771 * v4765)
   t58 = (v4782 >> 0x3c)
   t59 = (v4791 >> 0x20)
   t60 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
   t61 = (v4809 ^ v4807)
   t62 = (v4811 * v4807)
   t63 = (v4822 >> 0x3c)
   t64 = (v4831 >> 0x20)
   t65 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t66 = (v4800 ^ v4778)
   t67 = (v4847 * v4765)
   t68 = (v4840 ^ v4818)
   t69 = (v4858 * v4807)
   t70 = (v4865 ^ v4854)
   t71 = (v4876 ^ v4869)
   t72 = (v4887 ^ v4885)
   t73 = (v4889 * v4885)
   t74 = (v4900 >> 0x3c)
   t75 = (v4909 >> 0x20)
   t76 = (v4911 >> (zext<64>(extract<7:0>(v4902)) & 0x3f))
   t77 = (v4918 ^ v4896)
   t78 = (v4925 * v4885)
   t79 = (v4932 ^ v4854)
   t80 = (v4943 ^ v4936)
   t81 = (v4945 | v4878)
   t82 = concat(extract<63:8>(v4980), ((v4985 == 1) ? 0x1 : 0x0))
   t83 = concat(extract<63:8>(v4980), 0x0)
   t84 = (v4998 ^ v4996)
   t85 = (v5000 * v4996)
   t86 = (v5011 >> 0x3c)
   t87 = (v5020 >> 0x20)
   t88 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t89 = (v5029 ^ v5007)
   t90 = (v5036 * v4996)
   t91 = (v5043 ^ v4854)
   t92 = concat(0x0, ((v5062 == 1) ? 0x1 : 0x0))
   t93 = (v4767 ^ v5077)
   t94 = (v5079 * v5077)
   t95 = (v5090 >> 0x3c)
   t96 = (v5099 >> 0x20)
   t97 = (v5101 >> (zext<64>(extract<7:0>(v5092)) & 0x3f))
   t98 = (v5108 ^ v5086)
   t99 = (v5115 * v5077)
  t100 = (v5122 ^ v4854)
  t101 = (v5126 + v4464)
  t102 = (v5165 + v5157)
  t103 = (v5175 + v4438)
  t104 = (v5207 + v5199)
  t105 = (v5249 - v5242)
  t106 = (v5259 + v5251)
  t107 = (v5322 + v5316)
  t108 = concat(extract<63:8>(v4464), 0x1)
  t109 = zext<?>(v5420)
  t110 = (v5435 * v5428)
  t111 = (v5441 + v5437)
  t112 = (v5641 * v5365)
  t113 = (v5635 - v5649)
  t114 = (v5661 + v5653)
  t115 = (v5675 + v5681)
  t116 = (v5709 + v5701)
  t117 = (v5731 + v5723)
  t118 = (v5745 + v5649)
  t119 = (v5793 + v5785)
  t120 = (v5795 + v5232)
  t121 = (v7209 ^ v7205)
  t122 = (v7211 * v7205)
  t123 = (v7222 >> 0x3c)
  t124 = (v7231 >> 0x20)
  t125 = (v7233 >> (zext<64>(extract<7:0>(v7224)) & 0x3f))
  t126 = (v7240 ^ v7218)
  t127 = (v7270 * v7205)
  t128 = (v7283 ^ v7281)
  t129 = (v7285 * v7281)
  t130 = (v7296 >> 0x3c)
  t131 = (v7305 >> 0x20)
  t132 = (v7307 >> (zext<64>(extract<7:0>(v7298)) & 0x3f))
  t133 = (v7314 ^ v7292)
  t134 = (v7321 * v7281)
  t135 = (v7328 ^ v7277)
  t136 = (v7341 ^ v7339)
  t137 = (v7343 * v7339)
  t138 = (v7354 >> 0x3c)
  t139 = (v7363 >> 0x20)
  t140 = (v7365 >> (zext<64>(extract<7:0>(v7356)) & 0x3f))
  t141 = (v7379 + v7332)
  t142 = (v7372 ^ v7350)
  t143 = (v7389 * v7339)
  t144 = (v7396 ^ v7277)
  t145 = (v7409 ^ v7407)
  t146 = (v7411 * v7407)
  t147 = (v7422 >> 0x3c)
  t148 = (v7431 >> 0x20)
  t149 = (v7433 >> (zext<64>(extract<7:0>(v7424)) & 0x3f))
  t150 = (v7447 ^ v7400)
  t151 = (v7440 ^ v7418)
  t152 = (v7456 * v7407)
  t153 = (v7463 ^ v7277)
  t154 = (v7474 ^ v7467)
  t155 = (v7476 | v7449)
  t156 = concat(0x0, ((v7533 == 1) ? 0x1 : 0x0))
  t157 = (v7539 ^ v7537)
  t158 = (v7541 * v7537)
  t159 = (v7552 >> 0x3c)
  t160 = (v7561 >> 0x20)
  t161 = (v7563 >> (zext<64>(extract<7:0>(v7554)) & 0x3f))
  t162 = (v7570 ^ v7548)
  t163 = (v7592 * v7537)
  t164 = (v7599 ^ v7277)
  t165 = concat(0x0, ((v7625 == 1) ? 0x1 : 0x0))
  t166 = (v7633 ^ v7631)
  t167 = (v7635 * v7631)
  t168 = (v7646 >> 0x3c)
  t169 = (v7655 >> 0x20)
  t170 = (v7657 >> (zext<64>(extract<7:0>(v7648)) & 0x3f))
  t171 = zext<?>(v7671)
  t172 = (v7664 ^ v7642)
  t173 = (v7690 * v7631)
  t174 = (v7703 ^ v7701)
  t175 = (v7707 * v7701)
  t176 = (v7718 >> 0x3c)
  t177 = (v7727 >> 0x20)
  t178 = (v7729 >> (zext<64>(extract<7:0>(v7720)) & 0x3f))
  t179 = (v7736 ^ v7714)
  t180 = (v7743 * v7701)
  t181 = (v7750 ^ v7697)
  t182 = (v7761 ^ v7754)
  t183 = (v7772 ^ v7770)
  t184 = (v7774 * v7770)
  t185 = (v7785 >> 0x3c)
  t186 = (v7794 >> 0x20)
  t187 = (v7796 >> (zext<64>(extract<7:0>(v7787)) & 0x3f))
  t188 = (v7803 ^ v7781)
  t189 = (v7810 * v7770)
  t190 = (v7817 ^ v7697)
  t191 = (v7830 ^ v7828)
  t192 = (v7834 * v7828)
  t193 = (v7845 >> 0x3c)
  t194 = (v7854 >> 0x20)
  t195 = (v7856 >> (zext<64>(extract<7:0>(v7847)) & 0x3f))
  t196 = (v7870 ^ v7821)
  t197 = (v7872 | v7763)
  t198 = (v7863 ^ v7841)
  t199 = (v7886 * v7828)
  t200 = (v7893 ^ v7697)
  t201 = (v7904 ^ v7897)
  t202 = (v7381 * v7672)
  t203 = (v7956 - v7913)
  t204 = (v7906 | v7879)
  t205 = concat(0x0, ((v7982 == 1) ? 0x1 : 0x0))
  t206 = (v7998 ^ v7996)
  t207 = (v8000 * v7996)
  t208 = (v8011 >> 0x3c)
  t209 = (v8020 >> 0x20)
  t210 = (v8022 >> (zext<64>(extract<7:0>(v8013)) & 0x3f))
  t211 = zext<?>(v8051)
  t212 = (v8029 ^ v8007)
  t213 = (v8070 * v7996)
  t214 = (v8077 ^ v7697)
  t215 = (v7966 + v7913)
  t216 = (v8107 - v8099)
  t217 = (v8117 + v8109)
  t218 = (v8119 * v8052)
  t219 = (v8175 + v8099)
  t220 = (v8471 - v8179)
  t221 = (v8589 - v8179)
  t222 = (v8596 - v8494)
  t223 = (v8616 ^ v8612)
  t224 = (v8618 * v8612)
  t225 = (v8629 >> 0x3c)
  t226 = (v8638 >> 0x20)
  t227 = (v8640 >> (zext<64>(extract<7:0>(v8631)) & 0x3f))
  t228 = (v8654 + v8604)
  t229 = (v8647 ^ v8625)
  t230 = (v8664 * v8612)
  t231 = (v8677 ^ v8675)
  t232 = (v8679 * v8675)
  t233 = (v8690 >> 0x3c)
  t234 = (v8699 >> 0x20)
  t235 = (v8701 >> (zext<64>(extract<7:0>(v8692)) & 0x3f))
  t236 = (v8708 ^ v8686)
  t237 = (v8715 * v8675)
  t238 = (v8722 ^ v8671)
  t239 = (v8735 ^ v8733)
  t240 = (v8737 * v8733)
  t241 = (v8748 >> 0x3c)
  t242 = (v8757 >> 0x20)
  t243 = (v8759 >> (zext<64>(extract<7:0>(v8750)) & 0x3f))
  t244 = (v8773 ^ v8726)
  t245 = (v8766 ^ v8744)
  t246 = (v8782 * v8733)
  t247 = (v8789 ^ v8671)
  t248 = (v8800 ^ v8793)
  t249 = (v8802 | v8775)
  t250 = (v8818 ^ v8816)
  t251 = (v8820 * v8816)
  t252 = (v8831 >> 0x3c)
  t253 = (v8840 >> 0x20)
  t254 = (v8842 >> (zext<64>(extract<7:0>(v8833)) & 0x3f))
  t255 = (v8849 ^ v8827)
  t256 = (v8856 * v8816)
  t257 = (v8863 ^ v8671)
  t258 = (v8874 ^ v8867)
  t259 = (v8898 + v8179)
  t260 = (v8908 - v8900)
  t261 = (v8876 | v8809)
  t262 = concat(0x0, ((v8947 == 1) ? 0x1 : 0x0))
  t263 = (v8614 ^ v8951)
  t264 = (v8953 * v8951)
  t265 = (v8964 >> 0x3c)
  t266 = (v8973 >> 0x20)
  t267 = (v8975 >> (zext<64>(extract<7:0>(v8966)) & 0x3f))
  t268 = (v8982 ^ v8960)
  t269 = (v8996 * v8951)
  t270 = (v9003 ^ v8671)
  t271 = (v9007 - v8179)
  t272 = (v9014 - v8494)
  t273 = (v9046 + v9038)
  t274 = (v8900 + v5846)
  t275 = (v9072 + v9064)
  t276 = (v9139 - v9132)
  t277 = (v9141 + v9149)
  t278 = (v9159 | v7672)
  t279 = (v9161 | v9168)
  t280 = (v9170 * v9151)
  t281 = (v9132 + v9177)
  t282 = (v9183 - v9190)
  t283 = (v9198 + v9149)
  t284 = (v9151 - v9177)
  t285 = (v9214 - v9242)
  t286 = (v9242 + v9190)
  t287 = (v9262 + v9254)
  t288 = concat(extract<63:8>(v9324), 0x1)
  t289 = concat(extract<63:8>(v9324), 0x0)
  t290 = (v9514 | v9521)
  t291 = (v9523 * v9479)
  t292 = (v9542 + v9530)
  t293 = (v9578 - v9571)
  t294 = (v9588 + v9580)
  t295 = (v9600 * v9590)
  t296 = (v9626 - v9620)
  t297 = (v9642 + v9634)
  t298 = (v9590 - v9620)
  t299 = (v9620 + v9571)
  t300 = (v9652 - v9668)
  t301 = (v9660 + v9668)
  t302 = (v9688 + v9680)
  t303 = (v9732 - v9725)
  t304 = (v9742 + v9734)
  t305 = (v9864 * v9799)
  t306 = (v9872 - v9866)
  t307 = (v9799 - v9866)
  t308 = (v9902 - v9898)
  t309 = (v9866 + v6861)
  t310 = (v9834 - v5846)
  t311 = (v9942 + v9934)
  t312 = (v9952 * v9862)
  t313 = (v9960 * v9954)
  t314 = (v9966 | v9896)
  t315 = (v9980 + v9962)
  t316 = (v9994 | v9618)
  t317 = (v9944 * v9618)
  t318 = (v9962 - v9990)
  t319 = (v10020 + v10012)
  t320 = (v10022 * v9618)
  t321 = (v9618 * v9910)
  t322 = (v9918 - v10034)
  t323 = (v10038 - v9898)
  t324 = (v9926 + v9898)
  t325 = (v9910 - v10034)
  t326 = (v10054 + v10034)
  t327 = (v10062 - v10080)
  t328 = (v10070 + v10080)
  t329 = (v10125 - v10123)
  t330 = (v10001 | v10078)
  t331 = (v10127 * v10135)
  t332 = (v10142 + v10123)
  t333 = (v10176 - v10178)
  t334 = (v10180 - v10169)
  t335 = (v10198 + v10196)
  t336 = (v10200 * v10135)
  t337 = (v10222 + v10208)
  t338 = (v10251 - v10253)
  t339 = (v10267 * v10263)
  t340 = (v10275 + v10271)
  t341 = (v10249 + v10279)
  t342 = (v10289 + v10279)
  t343 = (v10312 * v10296)
  t344 = (v10304 - v10314)
  t345 = (v10326 + v10318)
  t346 = (v10296 - v10314)
  t347 = (v10340 - v10336)
  t348 = (v10263 + v10253)
  t349 = (v10368 * v10360)
  t350 = (v10370 + v10314)
  t351 = (v10374 + v10336)
  t352 = (v10409 - v10008)
  t353 = (v10008 + v10419)
  t354 = (v10429 + v10421)
  t355 = (v10464 + v10419)
  t356 = (v10466 + v8081)
  t357 = (v10012 - v10030)
  t358 = (v10501 + v10493)
  t359 = (v10493 - v10511)
  t360 = (v10523 + v10515)
  t361 = (v10545 + v10537)
  t362 = (v10567 + v10559)
  t363 = (v9956 + v6029)
  t364 = (v10581 + v9990)
  t365 = (v10589 + v10030)
  t366 = (v10597 + v10511)
  t367 = (v10637 + v10629)
  t368 = (v10639 + v9088)
  t369 = (v11572 - v11566)
  t370 = (v11576 - v11859)
  t371 = (v11874 + v11866)
  t372 = (v11859 + v11566)
  t373 = (v11888 + v11884)
  t374 = (v11747 - v12469)
  t375 = (v21454 - v21435)
  t376 = (v22390 ^ v22386)
  t377 = (v22392 * v22386)
  t378 = (v22403 >> 0x3c)
  t379 = (v22412 >> 0x20)
  t380 = (v22414 >> (zext<64>(extract<7:0>(v22405)) & 0x3f))
  t381 = (v22421 ^ v22399)
  t382 = (v22436 * v22386)
  t383 = (v22447 ^ v22451)
  t384 = (v22453 * v22451)
  t385 = (v22464 >> 0x3c)
  t386 = (v22473 >> 0x20)
  t387 = (v22475 >> (zext<64>(extract<7:0>(v22466)) & 0x3f))
  t388 = (v22482 ^ v22460)
  t389 = (v22489 * v22451)
  t390 = (v22496 ^ v22443)
  t391 = (v22507 ^ v22500)
  t392 = (v22516 ^ v22518)
  t393 = (v22520 * v22518)
  t394 = (v22531 >> 0x3c)
  t395 = (v22540 >> 0x20)
  t396 = (v22542 >> (zext<64>(extract<7:0>(v22533)) & 0x3f))
  t397 = (v22549 ^ v22527)
  t398 = (v22556 * v22518)
  t399 = (v22563 ^ v22443)
  t400 = (v22574 ^ v22576)
  t401 = (v22578 * v22576)
  t402 = (v22589 >> 0x3c)
  t403 = (v22598 >> 0x20)
  t404 = (v22600 >> (zext<64>(extract<7:0>(v22591)) & 0x3f))
  t405 = (v22614 ^ v22567)
  t406 = (v22616 | v22509)
  t407 = (v22607 ^ v22585)
  t408 = (v22630 * v22576)
  t409 = (v22637 ^ v22443)
  t410 = (v22648 ^ v22641)
  t411 = (v22650 | v22623)
  t412 = concat(0x0, ((v22705 == 1) ? 0x1 : 0x0))
  t413 = (v22709 ^ v22711)
  t414 = (v22713 * v22711)
  t415 = (v22724 >> 0x3c)
  t416 = (v22733 >> 0x20)
  t417 = (v22735 >> (zext<64>(extract<7:0>(v22726)) & 0x3f))
  t418 = (v22742 ^ v22720)
  t419 = (v22749 * v22711)
  t420 = (v22756 ^ v22443)
  t421 = (v22760 - v22767)
  t422 = (v22817 + v22769)
  t423 = zext<?>(v23075)
  t424 = (v22819 * v23076)
  t425 = (v23098 - v23094)
  t426 = (v23114 + v23106)
  t427 = (v23116 + v23163)
  t428 = (v22689 + v23094)
  t429 = (v23237 + v23225)
  t430 = (v23251 ^ v23247)
  t431 = (v23253 * v23247)
  t432 = (v23264 >> 0x3c)
  t433 = (v23273 >> 0x20)
  t434 = (v23275 >> (zext<64>(extract<7:0>(v23266)) & 0x3f))
  t435 = (v23289 - v23239)
  t436 = (v23282 ^ v23260)
  t437 = (v23299 * v23247)
  t438 = (v23312 ^ v23310)
  t439 = (v23314 * v23310)
  t440 = (v23325 >> 0x3c)
  t441 = (v23334 >> 0x20)
  t442 = (v23336 >> (zext<64>(extract<7:0>(v23327)) & 0x3f))
  t443 = (v23343 ^ v23321)
  t444 = (v23350 * v23310)
  t445 = (v23385 ^ v23306)
  t446 = concat(0x0, ((v23411 == 1) ? 0x1 : 0x0))
  t447 = zext<?>(v23415)
  t448 = (v23427 ^ v23425)
  t449 = (v23429 * v23425)
  t450 = (v23440 >> 0x3c)
  t451 = (v23449 >> 0x20)
  t452 = (v23451 >> (zext<64>(extract<7:0>(v23442)) & 0x3f))
  t453 = (v23458 ^ v23436)
  t454 = (v23465 * v23425)
  t455 = zext<?>(v23478)
  t456 = (v23472 ^ v23306)
  t457 = concat(0x0, ((v23508 == 1) ? 0x1 : 0x0))
  t458 = (v23523 ^ v23519)
  t459 = (v23525 * v23519)
  t460 = (v23536 >> 0x3c)
  t461 = (v23545 >> 0x20)
  t462 = (v23547 >> (zext<64>(extract<7:0>(v23538)) & 0x3f))
  t463 = (v23554 ^ v23532)
  t464 = (v23561 * v23519)
  t465 = (v23568 ^ v23306)
  t466 = concat(0x0, ((v23594 == 1) ? 0x1 : 0x0))
  t467 = zext<?>(v23598)
  t468 = (v23610 ^ v23608)
  t469 = (v23612 * v23608)
  t470 = (v23623 >> 0x3c)
  t471 = (v23632 >> 0x20)
  t472 = (v23634 >> (zext<64>(extract<7:0>(v23625)) & 0x3f))
  t473 = zext<?>(v23648)
  t474 = zext<?>(v23651)
  t475 = zext<?>(v23659)
  t476 = (v23641 ^ v23619)
  t477 = (v23669 * v23608)
  t478 = (v23676 ^ v23306)
  t479 = (v23698 - v22767)
  t480 = (v23700 - v23094)
  t481 = (v23708 - v23225)
  t482 = (v23716 - v23381)
  t483 = (v23732 + v23724)
  t484 = (v23742 + v23229)
  t485 = (v23750 + v23225)
  t486 = (v23758 + v23381)
  t487 = (v23774 + v23766)
  t488 = zext<?>(v23786)
  t489 = (v23734 * v23667)
  t490 = (v23795 ^ v23793)
  t491 = (v23797 * v23793)
  t492 = (v23808 >> 0x3c)
  t493 = (v23817 >> 0x20)
  t494 = (v23819 >> (zext<64>(extract<7:0>(v23810)) & 0x3f))
  t495 = (v23784 + v23789)
  t496 = (v23826 ^ v23804)
  t497 = (v23852 * v23793)
  t498 = (v23865 ^ v23863)
  t499 = (v23867 * v23863)
  t500 = (v23878 >> 0x3c)
  t501 = (v23887 >> 0x20)
  t502 = (v23889 >> (zext<64>(extract<7:0>(v23880)) & 0x3f))
  t503 = (v23896 ^ v23874)
  t504 = (v23903 * v23863)
  t505 = (v23859 ^ v23910)
  t506 = (v23921 ^ v23914)
  t507 = (v23932 ^ v23930)
  t508 = (v23934 * v23930)
  t509 = (v23945 >> 0x3c)
  t510 = (v23954 >> 0x20)
  t511 = (v23956 >> (zext<64>(extract<7:0>(v23947)) & 0x3f))
  t512 = (v23963 ^ v23941)
  t513 = (v23970 * v23930)
  t514 = (v23977 ^ v23910)
  t515 = extract<63:56>(v2048)
  t516 = extract<55:48>(v2048)
  t517 = extract<47:40>(v2048)
  t518 = extract<39:32>(v2048)
  t519 = extract<31:24>(v2048)
  t520 = extract<23:16>(v2048)
  t521 = extract<15:8>(v2048)
  t522 = extract<63:56>(v2050)
  t523 = extract<55:48>(v2050)
  t524 = extract<47:40>(v2050)
  t525 = extract<39:32>(v2050)
  t526 = extract<31:24>(v2050)
  t527 = extract<23:16>(v2050)
  t528 = extract<15:8>(v2050)
  t529 = extract<63:56>(v2054)
  t530 = extract<55:48>(v2054)
  t531 = extract<47:40>(v2054)
  t532 = extract<39:32>(v2054)
  t533 = extract<31:24>(v2054)
  t534 = extract<23:16>(v2054)
  t535 = extract<15:8>(v2054)
  t536 = extract<63:56>(v2058)
  t537 = extract<55:48>(v2058)
  t538 = extract<47:40>(v2058)
  t539 = extract<39:32>(v2058)
  t540 = extract<31:24>(v2058)
  t541 = extract<23:16>(v2058)
  t542 = extract<15:8>(v2058)
  t543 = extract<63:56>(v2056)
  t544 = extract<55:48>(v2056)
  t545 = extract<47:40>(v2056)
  t546 = extract<39:32>(v2056)
  t547 = extract<31:24>(v2056)
  t548 = extract<23:16>(v2056)
  t549 = extract<15:8>(v2056)
  t550 = extract<63:56>(v2051)
  t551 = extract<55:48>(v2051)
  t552 = extract<47:40>(v2051)
  t553 = extract<39:32>(v2051)
  t554 = extract<31:24>(v2051)
  t555 = extract<23:16>(v2051)
  t556 = extract<15:8>(v2051)
  t557 = extract<63:56>(v2053)
  t558 = extract<55:48>(v2053)
  t559 = extract<47:40>(v2053)
  t560 = extract<39:32>(v2053)
  t561 = extract<31:24>(v2053)
  t562 = extract<23:16>(v2053)
  t563 = extract<15:8>(v2053)
  t564 = extract<63:56>(v2055)
  t565 = extract<55:48>(v2055)
  t566 = extract<47:40>(v2055)
  t567 = extract<39:32>(v2055)
  t568 = extract<31:24>(v2055)
  t569 = extract<23:16>(v2055)
  t570 = extract<15:8>(v2055)
  t571 = extract<63:56>(v2057)
  t572 = extract<55:48>(v2057)
  t573 = extract<47:40>(v2057)
  t574 = extract<39:32>(v2057)
  t575 = extract<31:24>(v2057)
  t576 = extract<23:16>(v2057)
  t577 = extract<15:8>(v2057)
  t578 = extract<63:56>(v2403)
  t579 = extract<55:48>(v2403)
  t580 = extract<47:40>(v2403)
  t581 = extract<39:32>(v2403)
  t582 = extract<31:24>(v2403)
  t583 = extract<23:16>(v2403)
  t584 = extract<15:8>(v2403)
  t585 = extract<63:56>(v2059)
  t586 = extract<55:48>(v2059)
  t587 = extract<47:40>(v2059)
  t588 = extract<39:32>(v2059)
  t589 = extract<31:24>(v2059)
  t590 = extract<23:16>(v2059)
  t591 = extract<15:8>(v2059)
  t592 = extract<63:56>(v2049)
  t593 = extract<55:48>(v2049)
  t594 = extract<47:40>(v2049)
  t595 = extract<39:32>(v2049)
  t596 = extract<31:24>(v2049)
  t597 = extract<23:16>(v2049)
  t598 = extract<15:8>(v2049)
  t599 = extract<63:56>(v2805)
  t600 = extract<55:48>(v2805)
  t601 = extract<47:40>(v2805)
  t602 = extract<39:32>(v2805)
  t603 = extract<31:24>(v2805)
  t604 = extract<23:16>(v2805)
  t605 = extract<15:8>(v2805)
  t606 = extract<63:56>(v2818)
  t607 = extract<55:48>(v2818)
  t608 = extract<47:40>(v2818)
  t609 = extract<39:32>(v2818)
  t610 = extract<31:24>(v2818)
  t611 = extract<23:16>(v2818)
  t612 = extract<15:8>(v2818)
  t613 = (v4114 - v4121)
  t614 = (0x1 & ((v4052 == 1) ? 0x1 : 0x0))
  t615 = zext<?>(v4182)
  t616 = (extract<31:0>(v4140) & v4183)
  t617 = extract<63:56>(v4187)
  t618 = extract<55:48>(v4187)
  t619 = extract<47:40>(v4187)
  t620 = extract<39:32>(v4187)
  t621 = extract<31:24>(v4186)
  t622 = extract<23:16>(v4186)
  t623 = extract<15:8>(v4186)
  t624 = extract<63:56>(v4438)
  t625 = extract<55:48>(v4438)
  t626 = extract<47:40>(v4438)
  t627 = extract<39:32>(v4438)
  t628 = extract<31:24>(v4438)
  t629 = extract<23:16>(v4438)
  t630 = extract<15:8>(v4438)
  t631 = (v5047 - v5054)
  t632 = extract<63:56>(v5232)
  t633 = extract<55:48>(v5232)
  t634 = extract<47:40>(v5232)
  t635 = extract<39:32>(v5232)
  t636 = extract<31:24>(v5232)
  t637 = extract<23:16>(v5232)
  t638 = extract<15:8>(v5232)
  t639 = extract<63:56>(v5330)
  t640 = extract<55:48>(v5330)
  t641 = extract<47:40>(v5330)
  t642 = extract<39:32>(v5330)
  t643 = extract<31:24>(v5330)
  t644 = extract<23:16>(v5330)
  t645 = extract<15:8>(v5330)
  t646 = (0x1 & v4186)
  t647 = extract<63:56>(v5819)
  t648 = extract<55:48>(v5819)
  t649 = extract<47:40>(v5819)
  t650 = extract<39:32>(v5819)
  t651 = extract<31:24>(v5819)
  t652 = extract<23:16>(v5819)
  t653 = extract<15:8>(v5819)
  t654 = extract<63:56>(v5846)
  t655 = extract<55:48>(v5846)
  t656 = extract<47:40>(v5846)
  t657 = extract<39:32>(v5846)
  t658 = extract<31:24>(v5846)
  t659 = extract<23:16>(v5846)
  t660 = extract<15:8>(v5846)
  t661 = extract<63:56>(v5859)
  t662 = extract<55:48>(v5859)
  t663 = extract<47:40>(v5859)
  t664 = extract<39:32>(v5859)
  t665 = extract<31:24>(v5859)
  t666 = extract<23:16>(v5859)
  t667 = extract<15:8>(v5859)
  t668 = extract<63:56>(v5872)
  t669 = extract<55:48>(v5872)
  t670 = extract<47:40>(v5872)
  t671 = extract<39:32>(v5872)
  t672 = extract<31:24>(v5872)
  t673 = extract<23:16>(v5872)
  t674 = extract<15:8>(v5872)
  t675 = extract<63:56>(v6016)
  t676 = extract<55:48>(v6016)
  t677 = extract<47:40>(v6016)
  t678 = extract<39:32>(v6016)
  t679 = extract<31:24>(v6016)
  t680 = extract<23:16>(v6016)
  t681 = extract<15:8>(v6016)
  t682 = extract<63:56>(v6042)
  t683 = extract<55:48>(v6042)
  t684 = extract<47:40>(v6042)
  t685 = extract<39:32>(v6042)
  t686 = extract<31:24>(v6042)
  t687 = extract<23:16>(v6042)
  t688 = extract<15:8>(v6042)
  t689 = extract<63:56>(v6068)
  t690 = extract<55:48>(v6068)
  t691 = extract<47:40>(v6068)
  t692 = extract<39:32>(v6068)
  t693 = extract<31:24>(v6068)
  t694 = extract<23:16>(v6068)
  t695 = extract<15:8>(v6068)
  t696 = extract<63:56>(v6081)
  t697 = extract<55:48>(v6081)
  t698 = extract<47:40>(v6081)
  t699 = extract<39:32>(v6081)
  t700 = extract<31:24>(v6081)
  t701 = extract<23:16>(v6081)
  t702 = extract<15:8>(v6081)
  t703 = extract<63:56>(v6096)
  t704 = extract<55:48>(v6096)
  t705 = extract<47:40>(v6096)
  t706 = extract<39:32>(v6096)
  t707 = extract<31:24>(v6096)
  t708 = extract<23:16>(v6096)
  t709 = extract<15:8>(v6096)
  t710 = extract<63:56>(v6111)
  t711 = extract<55:48>(v6111)
  t712 = extract<47:40>(v6111)
  t713 = extract<39:32>(v6111)
  t714 = extract<31:24>(v6111)
  t715 = extract<23:16>(v6111)
  t716 = extract<15:8>(v6111)
  t717 = extract<63:56>(v6012)
  t718 = extract<55:48>(v6012)
  t719 = extract<47:40>(v6012)
  t720 = extract<39:32>(v6012)
  t721 = extract<31:24>(v6012)
  t722 = extract<23:16>(v6012)
  t723 = extract<15:8>(v6012)
  t724 = extract<63:56>(v6109)
  t725 = extract<55:48>(v6109)
  t726 = extract<47:40>(v6109)
  t727 = extract<39:32>(v6109)
  t728 = extract<31:24>(v6109)
  t729 = extract<23:16>(v6109)
  t730 = extract<15:8>(v6109)
  t731 = extract<63:56>(v6094)
  t732 = extract<55:48>(v6094)
  t733 = extract<47:40>(v6094)
  t734 = extract<39:32>(v6094)
  t735 = extract<31:24>(v6094)
  t736 = extract<23:16>(v6094)
  t737 = extract<15:8>(v6094)
  t738 = extract<63:56>(v6599)
  t739 = extract<55:48>(v6599)
  t740 = extract<47:40>(v6599)
  t741 = extract<39:32>(v6599)
  t742 = extract<31:24>(v6599)
  t743 = extract<23:16>(v6599)
  t744 = extract<15:8>(v6599)
  t745 = (v7603 - v7610)
  t746 = (extract<31:0>(v7629) & extract<31:0>(v7535))
  t747 = extract<63:56>(v7672)
  t748 = extract<55:48>(v7672)
  t749 = extract<47:40>(v7672)
  t750 = extract<39:32>(v7672)
  t751 = extract<31:24>(v7671)
  t752 = extract<23:16>(v7671)
  t753 = extract<15:8>(v7671)
  t754 = (extract<31:0>(v7994) & 0x1)
  t755 = extract<63:56>(v8052)
  t756 = extract<55:48>(v8052)
  t757 = extract<47:40>(v8052)
  t758 = extract<39:32>(v8052)
  t759 = extract<31:24>(v8051)
  t760 = extract<23:16>(v8051)
  t761 = extract<15:8>(v8051)
  t762 = extract<63:56>(v8081)
  t763 = extract<55:48>(v8081)
  t764 = extract<47:40>(v8081)
  t765 = extract<39:32>(v8081)
  t766 = extract<31:24>(v8081)
  t767 = extract<23:16>(v8081)
  t768 = extract<15:8>(v8081)
  t769 = extract<63:56>(v9088)
  t770 = extract<55:48>(v9088)
  t771 = extract<47:40>(v9088)
  t772 = extract<39:32>(v9088)
  t773 = extract<31:24>(v9088)
  t774 = extract<23:16>(v9088)
  t775 = extract<15:8>(v9088)
  t776 = extract<63:56>(v9096)
  t777 = extract<55:48>(v9096)
  t778 = extract<47:40>(v9096)
  t779 = extract<39:32>(v9096)
  t780 = extract<31:24>(v9096)
  t781 = extract<23:16>(v9096)
  t782 = extract<15:8>(v9096)
  t783 = extract<63:56>(v9324)
  t784 = extract<55:48>(v9324)
  t785 = extract<47:40>(v9324)
  t786 = extract<39:32>(v9324)
  t787 = extract<31:24>(v9324)
  t788 = extract<23:16>(v9324)
  t789 = extract<15:8>(v9324)
  t790 = extract<63:56>(v9550)
  t791 = extract<55:48>(v9550)
  t792 = extract<47:40>(v9550)
  t793 = extract<39:32>(v9550)
  t794 = extract<31:24>(v9550)
  t795 = extract<23:16>(v9550)
  t796 = extract<15:8>(v9550)
  t797 = extract<63:56>(v9600)
  t798 = extract<55:48>(v9600)
  t799 = extract<47:40>(v9600)
  t800 = extract<39:32>(v9600)
  t801 = extract<63:56>(v9702)
  t802 = extract<55:48>(v9702)
  t803 = extract<47:40>(v9702)
  t804 = extract<39:32>(v9702)
  t805 = extract<31:24>(v9702)
  t806 = extract<23:16>(v9702)
  t807 = extract<15:8>(v9702)
  t808 = extract<63:56>(v10104)
  t809 = extract<55:48>(v10104)
  t810 = extract<47:40>(v10104)
  t811 = extract<39:32>(v10104)
  t812 = extract<31:24>(v10104)
  t813 = extract<23:16>(v10104)
  t814 = extract<15:8>(v10104)
  t815 = extract<63:56>(v10146)
  t816 = extract<55:48>(v10146)
  t817 = extract<47:40>(v10146)
  t818 = extract<39:32>(v10146)
  t819 = extract<31:24>(v10146)
  t820 = extract<23:16>(v10146)
  t821 = extract<15:8>(v10146)
  t822 = extract<63:56>(v10230)
  t823 = extract<55:48>(v10230)
  t824 = extract<47:40>(v10230)
  t825 = extract<39:32>(v10230)
  t826 = extract<31:24>(v10230)
  t827 = extract<23:16>(v10230)
  t828 = extract<15:8>(v10230)
  t829 = extract<63:56>(v10390)
  t830 = extract<55:48>(v10390)
  t831 = extract<47:40>(v10390)
  t832 = extract<39:32>(v10390)
  t833 = extract<31:24>(v10390)
  t834 = extract<23:16>(v10390)
  t835 = extract<15:8>(v10390)
  t836 = extract<63:56>(v10445)
  t837 = extract<55:48>(v10445)
  t838 = extract<47:40>(v10445)
  t839 = extract<31:24>(v10445)
  t840 = extract<23:16>(v10445)
  t841 = extract<15:8>(v10445)
  t842 = extract<63:56>(v10474)
  t843 = extract<55:48>(v10474)
  t844 = extract<47:40>(v10474)
  t845 = extract<39:32>(v10474)
  t846 = extract<31:24>(v10474)
  t847 = extract<23:16>(v10474)
  t848 = extract<15:8>(v10474)
  t849 = extract<63:56>(v10683)
  t850 = extract<55:48>(v10683)
  t851 = extract<47:40>(v10683)
  t852 = extract<39:32>(v10683)
  t853 = extract<31:24>(v10683)
  t854 = extract<23:16>(v10683)
  t855 = extract<15:8>(v10683)
  t856 = extract<63:56>(v10693)
  t857 = extract<55:48>(v10693)
  t858 = extract<47:40>(v10693)
  t859 = extract<39:32>(v10693)
  t860 = extract<31:24>(v10693)
  t861 = extract<23:16>(v10693)
  t862 = extract<15:8>(v10693)
  t863 = extract<63:56>(v10695)
  t864 = extract<55:48>(v10695)
  t865 = extract<47:40>(v10695)
  t866 = extract<39:32>(v10695)
  t867 = extract<31:24>(v10695)
  t868 = extract<23:16>(v10695)
  t869 = extract<15:8>(v10695)
  t870 = extract<63:56>(v10703)
  t871 = extract<55:48>(v10703)
  t872 = extract<47:40>(v10703)
  t873 = extract<39:32>(v10703)
  t874 = extract<31:24>(v10703)
  t875 = extract<23:16>(v10703)
  t876 = extract<15:8>(v10703)
  t877 = extract<63:56>(v10715)
  t878 = extract<55:48>(v10715)
  t879 = extract<47:40>(v10715)
  t880 = extract<39:32>(v10715)
  t881 = extract<31:24>(v10715)
  t882 = extract<23:16>(v10715)
  t883 = extract<15:8>(v10715)
  t884 = extract<63:56>(v10983)
  t885 = extract<55:48>(v10983)
  t886 = extract<47:40>(v10983)
  t887 = extract<39:32>(v10983)
  t888 = extract<31:24>(v10983)
  t889 = extract<23:16>(v10983)
  t890 = extract<15:8>(v10983)
  t891 = extract<63:56>(v11030)
  t892 = extract<55:48>(v11030)
  t893 = extract<47:40>(v11030)
  t894 = extract<39:32>(v11030)
  t895 = extract<31:24>(v11030)
  t896 = extract<23:16>(v11030)
  t897 = extract<15:8>(v11030)
  t898 = extract<63:56>(v10733)
  t899 = extract<55:48>(v10733)
  t900 = extract<47:40>(v10733)
  t901 = extract<39:32>(v10733)
  t902 = extract<31:24>(v10733)
  t903 = extract<23:16>(v10733)
  t904 = extract<15:8>(v10733)
  t905 = extract<63:56>(v11108)
  t906 = extract<55:48>(v11108)
  t907 = extract<47:40>(v11108)
  t908 = extract<39:32>(v11108)
  t909 = extract<31:24>(v11108)
  t910 = extract<23:16>(v11108)
  t911 = extract<15:8>(v11108)
  t912 = extract<63:56>(v10717)
  t913 = extract<55:48>(v10717)
  t914 = extract<47:40>(v10717)
  t915 = extract<39:32>(v10717)
  t916 = extract<31:24>(v10717)
  t917 = extract<23:16>(v10717)
  t918 = extract<15:8>(v10717)
  t919 = extract<63:56>(v10719)
  t920 = extract<55:48>(v10719)
  t921 = extract<47:40>(v10719)
  t922 = extract<39:32>(v10719)
  t923 = extract<31:24>(v10719)
  t924 = extract<23:16>(v10719)
  t925 = extract<15:8>(v10719)
  t926 = extract<63:56>(v10725)
  t927 = extract<55:48>(v10725)
  t928 = extract<47:40>(v10725)
  t929 = extract<39:32>(v10725)
  t930 = extract<31:24>(v10725)
  t931 = extract<23:16>(v10725)
  t932 = extract<15:8>(v10725)
  t933 = extract<63:56>(v11105)
  t934 = extract<55:48>(v11105)
  t935 = extract<47:40>(v11105)
  t936 = extract<39:32>(v11105)
  t937 = extract<31:24>(v11105)
  t938 = extract<23:16>(v11105)
  t939 = extract<15:8>(v11105)
  t940 = extract<63:56>(v10735)
  t941 = extract<55:48>(v10735)
  t942 = extract<47:40>(v10735)
  t943 = extract<39:32>(v10735)
  t944 = extract<31:24>(v10735)
  t945 = extract<23:16>(v10735)
  t946 = extract<15:8>(v10735)
  t947 = extract<63:56>(v10739)
  t948 = extract<55:48>(v10739)
  t949 = extract<47:40>(v10739)
  t950 = extract<39:32>(v10739)
  t951 = extract<31:24>(v10739)
  t952 = extract<23:16>(v10739)
  t953 = extract<15:8>(v10739)
  t954 = extract<63:56>(v11540)
  t955 = extract<55:48>(v11540)
  t956 = extract<47:40>(v11540)
  t957 = extract<39:32>(v11540)
  t958 = extract<31:24>(v11540)
  t959 = extract<23:16>(v11540)
  t960 = extract<15:8>(v11540)
  t961 = extract<63:56>(v11566)
  t962 = extract<55:48>(v11566)
  t963 = extract<47:40>(v11566)
  t964 = extract<39:32>(v11566)
  t965 = extract<31:24>(v11566)
  t966 = extract<23:16>(v11566)
  t967 = extract<15:8>(v11566)
  t968 = extract<63:56>(v11680)
  t969 = extract<55:48>(v11680)
  t970 = extract<47:40>(v11680)
  t971 = extract<39:32>(v11680)
  t972 = extract<31:24>(v11680)
  t973 = extract<23:16>(v11680)
  t974 = extract<15:8>(v11680)
  t975 = extract<63:56>(v11708)
  t976 = extract<55:48>(v11708)
  t977 = extract<47:40>(v11708)
  t978 = extract<39:32>(v11708)
  t979 = extract<31:24>(v11708)
  t980 = extract<23:16>(v11708)
  t981 = extract<15:8>(v11708)
  t982 = extract<63:56>(v11721)
  t983 = extract<55:48>(v11721)
  t984 = extract<47:40>(v11721)
  t985 = extract<39:32>(v11721)
  t986 = extract<31:24>(v11721)
  t987 = extract<23:16>(v11721)
  t988 = extract<15:8>(v11721)
  t989 = extract<63:56>(v11734)
  t990 = extract<55:48>(v11734)
  t991 = extract<47:40>(v11734)
  t992 = extract<39:32>(v11734)
  t993 = extract<31:24>(v11734)
  t994 = extract<23:16>(v11734)
  t995 = extract<15:8>(v11734)
  t996 = extract<63:56>(v11775)
  t997 = extract<55:48>(v11775)
  t998 = extract<47:40>(v11775)
  t999 = extract<39:32>(v11775)
  t1000 = extract<31:24>(v11775)
  t1001 = extract<23:16>(v11775)
  t1002 = extract<15:8>(v11775)
  t1003 = extract<63:56>(v12471)
  t1004 = extract<55:48>(v12471)
  t1005 = extract<47:40>(v12471)
  t1006 = extract<39:32>(v12471)
  t1007 = extract<31:24>(v12471)
  t1008 = extract<23:16>(v12471)
  t1009 = extract<15:8>(v12471)
  t1010 = extract<63:56>(v21435)
  t1011 = extract<55:48>(v21435)
  t1012 = extract<47:40>(v21435)
  t1013 = extract<39:32>(v21435)
  t1014 = extract<31:24>(v21435)
  t1015 = extract<23:16>(v21435)
  t1016 = extract<15:8>(v21435)
  t1017 = extract<63:56>(v21470)
  t1018 = extract<55:48>(v21470)
  t1019 = extract<47:40>(v21470)
  t1020 = extract<39:32>(v21470)
  t1021 = extract<31:24>(v21470)
  t1022 = extract<23:16>(v21470)
  t1023 = extract<15:8>(v21470)
  t1024 = (extract<31:0>(v22707) & 0x1)
  t1025 = extract<63:56>(v23076)
  t1026 = extract<55:48>(v23076)
  t1027 = extract<47:40>(v23076)
  t1028 = extract<39:32>(v23076)
  t1029 = extract<31:24>(v23075)
  t1030 = extract<23:16>(v23075)
  t1031 = extract<15:8>(v23075)
  t1032 = (v23389 - v23396)
  t1033 = extract<31:0>(v23413)
  t1034 = ((v23411 == 1) ? 0x1 : 0x0)
  t1035 = (v23415 & 0x1)
  t1036 = (v23486 - v23493)
  t1037 = extract<31:0>(v23510)
  t1038 = (v23572 - v23579)
  t1039 = extract<31:0>(v23596)
  t1040 = (v23648 & v23598)
  t1041 = (v23651 & v23478)
  t1042 = extract<63:56>(v23680)
  t1043 = extract<55:48>(v23680)
  t1044 = extract<47:40>(v23680)
  t1045 = extract<39:32>(v23680)
  t1046 = extract<31:24>(v23680)
  t1047 = extract<23:16>(v23680)
  t1048 = extract<15:8>(v23680)
  t1049 = extract<31:0>(v11680)
  t1050 = extract<63:56>(v23833)
  t1051 = extract<55:48>(v23833)
  t1052 = extract<47:40>(v23833)
  t1053 = extract<39:32>(v23833)
  t1054 = extract<31:24>(v23833)
  t1055 = extract<23:16>(v23833)
  t1056 = extract<15:8>(v23833)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b4a04b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141050071: mov rbp, rsp
    rbp = v2770;

    // 0x14105007b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141050083: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14105008f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14105009b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1410500a3: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1410500bb: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1410500c3: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141050191: mov r8, rdi
    r8 = v3067;

    // 0x1410501c9: sub rdi, rsi
    rdi = v3122;

    // 0x141050217: add r8, r10
    r8 = v3194;

    // 0x141050234: mov rax, r14
    rax = v2848;

    // 0x141050237: mov rbx, r14
    rbx = v2848;

    // 0x14105023a: xor rbx, r11
    rbx = v3231;

    // 0x141050241: mov rcx, rbx
    rcx = v3244;

    // 0x141050248: mov rdi, rbx
    rdi = v3244;

    // 0x141050270: mov r11, r14
    r11 = v2848;

    // 0x141050273: xor r11, r10
    r11 = v3294;

    // 0x14105027a: mov rcx, r11
    rcx = v3305;

    // 0x141050281: mov rbx, r11
    rbx = v3305;

    // 0x1410502ac: xor r14, r11
    r14 = v3362;

    // 0x1410502b3: mov rcx, r14
    rcx = v3371;

    // 0x1410502ba: mov rdi, r14
    rdi = v3371;

    // 0x1410502d8: mov r14, rax
    r14 = v3233;

    // 0x1410502df: xor r14, r11
    r14 = v3418;

    // 0x1410502e6: mov rcx, r14
    rcx = v3440;

    // 0x1410502f4: mov r12, r14
    r12 = v3440;

    // 0x141050329: add rsi, r12
    rsi = v3516;

    // 0x141050353: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2963;

    // 0x14105036a: mov rdi, rax
    rdi = v3233;

    // 0x14105036d: xor rdi, rdx
    rdi = v3610;

    // 0x141050374: mov rcx, rdi
    rcx = v3621;

    // 0x14105037b: mov r11, rdi
    r11 = v3621;

    // 0x141050385: mov rax, qword ptr [rbp - 0x10]
    rax = v3005;

    // 0x1410503e2: mov r8, qword ptr [rbp - 0x48]
    r8 = v2818;

    // 0x1410503e6: mov rdi, r8
    rdi = v3765;

    // 0x1410503e9: xor rdi, rdx
    rdi = t1;

    // 0x1410503ec: imul rdi, rdx
    rdi = t2;

    // 0x1410503f0: mov rcx, rdi
    rcx = v3776;

    // 0x1410503f3: shr rcx, 0x3c
    rcx = t3;

    // 0x1410503f7: mov rsi, rdi
    rsi = v3776;

    // 0x1410503fa: shr rsi, 0x20
    rsi = t4;

    // 0x1410503fe: shr rsi, cl
    rsi = t5;

    // 0x141050401: xor rsi, rdi
    rsi = t6;

    // 0x14105040e: mov r9, r8
    r9 = v3765;

    // 0x141050411: mov r12, r8
    r12 = v3765;

    // 0x141050414: xor r9, rdi
    r9 = t7;

    // 0x141050417: imul r9, rdi
    r9 = t8;

    // 0x14105041b: mov rcx, r9
    rcx = v3825;

    // 0x14105041e: shr rcx, 0x3c
    rcx = t9;

    // 0x141050422: mov r8, r9
    r8 = v3825;

    // 0x141050425: shr r8, 0x20
    r8 = t10;

    // 0x141050429: shr r8, cl
    r8 = t11;

    // 0x14105042c: imul rsi, rdx
    rsi = t12;

    // 0x141050430: xor r8, r9
    r8 = t13;

    // 0x141050433: imul r8, rdi
    r8 = t14;

    // 0x141050437: xor r8, rsi
    r8 = t15;

    // 0x141050444: mov rdi, r12
    rdi = v3816;

    // 0x141050447: xor rdi, rdx
    rdi = t16;

    // 0x14105044a: imul rdi, rdx
    rdi = t17;

    // 0x14105044e: mov rcx, rdi
    rcx = v3887;

    // 0x141050451: shr rcx, 0x3c
    rcx = t18;

    // 0x141050455: mov r9, rdi
    r9 = v3887;

    // 0x141050458: shr r9, 0x20
    r9 = t19;

    // 0x14105045c: shr r9, cl
    r9 = t20;

    // 0x141050469: xor rcx, r8
    rcx = t21;

    // 0x14105046c: xor r9, rdi
    r9 = t22;

    // 0x14105046f: imul r9, rdx
    r9 = t23;

    // 0x141050473: xor r9, rsi
    r9 = t24;

    // 0x141050480: xor rdx, r9
    rdx = t25;

    // 0x1410504a2: sub r11, rbx
    r11 = v3985;

    // 0x1410504a5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2792;

    // 0x1410504a9: add rdi, rbx
    rdi = v3995;

    // 0x1410504c1: imul r11, r14
    r11 = v4035;

    // 0x1410504c5: or rdx, rcx
    rdx = t26;

    // 0x1410504c8: sete dl
    rdx = t27;

    // 0x1410504d5: mov r9, r12
    r9 = v3816;

    // 0x1410504d8: xor r9, r8
    r9 = t28;

    // 0x1410504db: imul r9, r8
    r9 = t29;

    // 0x1410504df: mov rcx, r9
    rcx = v4067;

    // 0x1410504e2: shr rcx, 0x3c
    rcx = t30;

    // 0x1410504e6: mov r10, r9
    r10 = v4067;

    // 0x1410504e9: shr r10, 0x20
    r10 = t31;

    // 0x1410504ed: shr r10, cl
    r10 = t32;

    // 0x1410504f0: xor r10, r9
    r10 = t33;

    // 0x1410504f3: imul r10, r8
    r10 = t34;

    // 0x1410504f7: and al, dl
    rax = t35;

    // 0x1410504f9: xor r10, rsi
    r10 = t36;

    // 0x14105050b: sete dl
    rdx = t37;

    // 0x14105050e: mov rdi, rdx
    rdi = v4138;

    // 0x14105051b: mov r8, r12
    r8 = v3816;

    // 0x14105051e: xor r8, rdx
    r8 = t38;

    // 0x141050521: imul r8, rdx
    r8 = t39;

    // 0x141050525: mov rcx, r8
    rcx = v4153;

    // 0x141050528: shr rcx, 0x3c
    rcx = t40;

    // 0x14105052c: mov r9, r8
    r9 = v4153;

    // 0x14105052f: shr r9, 0x20
    r9 = t41;

    // 0x141050533: shr r9, cl
    r9 = t42;

    // 0x141050536: movzx eax, al
    rax = t43;

    // 0x141050539: and edi, eax
    rdi = t44;

    // 0x141050542: xor r9, r8
    r9 = t45;

    // 0x141050545: imul r9, rdx
    r9 = t46;

    // 0x141050549: xor r9, rsi
    r9 = t47;

    // 0x141050556: add r10, r9
    r10 = t48;

    // 0x141050563: mov r15, qword ptr [rbp - 0x40]
    r15 = v3233;

    // 0x141050567: mov rax, r15
    rax = v4235;

    // 0x14105056a: xor rax, r8
    rax = v4233;

    // 0x141050571: mov rcx, rax
    rcx = v4246;

    // 0x141050578: mov rsi, rax
    rsi = v4246;

    // 0x14105058f: mov r9, r15
    r9 = v4235;

    // 0x141050592: xor r9, rdx
    r9 = v4282;

    // 0x141050599: mov rcx, r9
    rcx = v4293;

    // 0x1410505a0: mov rax, r9
    rax = v4293;

    // 0x1410505c2: mov r8, r15
    r8 = v4235;

    // 0x1410505c5: xor r8, rdx
    r8 = v4344;

    // 0x1410505cc: mov rcx, r8
    rcx = v4355;

    // 0x1410505d3: mov r9, r8
    r9 = v4355;

    // 0x141050601: mov rsi, rdx
    rsi = v4413;

    // 0x141050607: add r10, rbx
    r10 = t49;

    // 0x14105060a: imul r10, rdi
    r10 = t50;

    // 0x141050612: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3067;

    // 0x14105061b: sub rbx, r10
    rbx = t51;

    // 0x141050628: add r12, rbx
    r12 = t52;

    // 0x14105064b: mov r8, r15
    r8 = v4235;

    // 0x14105064e: xor r8, rdx
    r8 = v4519;

    // 0x141050655: mov rcx, r8
    rcx = v4530;

    // 0x14105065c: mov r9, r8
    r9 = v4530;

    // 0x141050666: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3541;

    // 0x1410506a2: mov rdi, rdx
    rdi = v4619;

    // 0x1410506b3: mov rsi, r15
    rsi = v4235;

    // 0x1410506b6: xor rsi, rdx
    rsi = v4639;

    // 0x1410506bd: mov rcx, rsi
    rcx = v4650;

    // 0x1410506c4: mov r13, rsi
    r13 = v4650;

    // 0x1410506d8: lea rax, [rbx + r13]
    rax = t53;

    // 0x1410506e0: sub rax, r12
    rax = v4697;

    // 0x1410506ed: add r9, rax
    r9 = t54;

    // 0x1410506fc: mov rax, rbx
    rax = v4464;

    // 0x1410506ff: sub rax, rcx
    rax = v4745;

    // 0x14105070c: add r10, rax
    r10 = t55;

    // 0x141050719: mov r12, qword ptr [rbp - 0x48]
    r12 = v2818;

    // 0x14105071d: mov rsi, r12
    rsi = v4767;

    // 0x141050720: xor rsi, r15
    rsi = t56;

    // 0x141050723: imul rsi, r15
    rsi = t57;

    // 0x141050727: mov rcx, rsi
    rcx = v4778;

    // 0x14105072a: shr rcx, 0x3c
    rcx = t58;

    // 0x14105072e: mov rdi, rsi
    rdi = v4778;

    // 0x141050731: shr rdi, 0x20
    rdi = t59;

    // 0x141050735: shr rdi, cl
    rdi = t60;

    // 0x141050742: mov rdx, r12
    rdx = v4767;

    // 0x141050745: xor rdx, r8
    rdx = t61;

    // 0x141050748: imul rdx, r8
    rdx = t62;

    // 0x14105074c: mov rcx, rdx
    rcx = v4818;

    // 0x14105074f: shr rcx, 0x3c
    rcx = t63;

    // 0x141050753: mov rax, rdx
    rax = v4818;

    // 0x141050756: shr rax, 0x20
    rax = t64;

    // 0x14105075a: shr rax, cl
    rax = t65;

    // 0x14105075d: xor rdi, rsi
    rdi = t66;

    // 0x141050760: imul rdi, r15
    rdi = t67;

    // 0x141050764: xor rax, rdx
    rax = t68;

    // 0x141050767: imul rax, r8
    rax = t69;

    // 0x14105076b: xor rax, rdi
    rax = t70;

    // 0x141050778: xor r8, rax
    r8 = t71;

    // 0x141050785: mov rdx, r12
    rdx = v4767;

    // 0x141050788: xor rdx, rax
    rdx = t72;

    // 0x14105078b: imul rdx, rax
    rdx = t73;

    // 0x14105078f: mov rcx, rdx
    rcx = v4896;

    // 0x141050792: shr rcx, 0x3c
    rcx = t74;

    // 0x141050796: mov rsi, rdx
    rsi = v4896;

    // 0x141050799: shr rsi, 0x20
    rsi = t75;

    // 0x14105079d: shr rsi, cl
    rsi = t76;

    // 0x1410507a0: xor rsi, rdx
    rsi = t77;

    // 0x1410507a3: imul rsi, rax
    rsi = t78;

    // 0x1410507a7: xor rsi, rdi
    rsi = t79;

    // 0x1410507b4: xor rax, rsi
    rax = t80;

    // 0x1410507b7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2869;

    // 0x1410507cb: or rax, r8
    rax = t81;

    // 0x1410507ce: sete al
    rax = t82;

    // 0x1410507d1: and al, dl
    rax = t83;

    // 0x1410507dd: mov rsi, r12
    rsi = v4767;

    // 0x1410507e0: xor rsi, rdx
    rsi = t84;

    // 0x1410507e3: imul rsi, rdx
    rsi = t85;

    // 0x1410507e7: mov rcx, rsi
    rcx = v5007;

    // 0x1410507ea: shr rcx, 0x3c
    rcx = t86;

    // 0x1410507ee: mov r15, rsi
    r15 = v5007;

    // 0x1410507f1: shr r15, 0x20
    r15 = t87;

    // 0x1410507f5: shr r15, cl
    r15 = t88;

    // 0x1410507f8: xor r15, rsi
    r15 = t89;

    // 0x1410507fb: imul r15, rdx
    r15 = t90;

    // 0x1410507ff: xor r15, rdi
    r15 = t91;

    // 0x141050815: sete r15b
    r15 = t92;

    // 0x141050829: xor r12, rax
    r12 = t93;

    // 0x14105082c: imul r12, rax
    r12 = t94;

    // 0x141050830: mov rcx, r12
    rcx = v5086;

    // 0x141050833: shr rcx, 0x3c
    rcx = t95;

    // 0x141050837: mov rdx, r12
    rdx = v5086;

    // 0x14105083a: shr rdx, 0x20
    rdx = t96;

    // 0x14105083e: shr rdx, cl
    rdx = t97;

    // 0x141050841: xor rdx, r12
    rdx = t98;

    // 0x141050844: imul rdx, rax
    rdx = t99;

    // 0x141050848: xor rdx, rdi
    rdx = t100;

    // 0x14105084b: add rdx, rbx
    rdx = t101;

    // 0x14105084e: sub rdx, qword ptr [rbp - 0x60]
    rdx = v5133;

    // 0x141050852: sub rdx, r9
    rdx = v5141;

    // 0x141050855: sub rdx, r10
    rdx = v5149;

    // 0x141050862: add rax, rdx
    rax = t102;

    // 0x141050869: add r11, qword ptr [rbp - 0x70]
    r11 = t103;

    // 0x14105086d: add r11, qword ptr [rbp - 0x68]
    r11 = v5183;

    // 0x141050871: add r11, r10
    r11 = v5191;

    // 0x14105087e: add r8, r11
    r8 = t104;

    // 0x141050889: add r8, rax
    r8 = v5209;

    // 0x14105089a: mov rax, qword ptr [rbp - 0xa8]
    rax = v2805;

    // 0x1410508a1: sub rax, rdx
    rax = t105;

    // 0x1410508ae: add rsi, rax
    rsi = t106;

    // 0x1410508bc: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3037;

    // 0x1410508c3: or r9, r10
    r9 = v5280;

    // 0x1410508c6: mov rax, r15
    rax = v5070;

    // 0x1410508c9: mov r11, qword ptr [rbp - 0x58]
    r11 = v4963;

    // 0x1410508cd: or rax, r11
    rax = v5291;

    // 0x1410508d0: or r9, rax
    r9 = v5282;

    // 0x1410508d3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4619;

    // 0x1410508d7: or r9, rcx
    r9 = v5300;

    // 0x1410508da: imul r9, rsi
    r9 = v5261;

    // 0x1410508eb: add rsi, r9
    rsi = t107;

    // 0x1410508f2: mov r15, qword ptr [rbp - 0x78]
    r15 = v4482;

    // 0x141050902: mov r9, qword ptr [rbp - 0x88]
    r9 = v4187;

    // 0x141050909: or edx, r9d
    rdx = t44;

    // 0x14105090c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4595;

    // 0x141050914: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x141050924: setne bl
    rbx = t108;

    // 0x141050927: mov rsi, r10
    rsi = v5280;

    // 0x141050931: and esi, edx
    rsi = t109;

    // 0x141050933: or rsi, rax
    rsi = v5421;

    // 0x141050940: imul rax, rsi
    rax = t110;

    // 0x14105094e: add rdx, rax
    rdx = t111;

    // 0x14105095e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4016;

    // 0x141050965: mov rax, rsi
    rax = v5466;

    // 0x141050968: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2792;

    // 0x14105097c: mov rax, rcx
    rax = v5307;

    // 0x14105097f: or rax, r14
    rax = v3978;

    // 0x141050982: imul rdx, rax
    rdx = v5482;

    // 0x1410509ab: add rsi, rax
    rsi = v5531;

    // 0x1410509f8: add rdx, rax
    rdx = v5600;

    // 0x141050a03: mov rax, r14
    rax = v3978;

    // 0x141050a10: imul r14, rdx
    r14 = v5633;

    // 0x141050a21: imul rdx, r9
    rdx = t112;

    // 0x141050a25: sub r14, rdx
    r14 = t113;

    // 0x141050a32: add rsi, r14
    rsi = t114;

    // 0x141050a43: imul rax, rdi
    rax = v5675;

    // 0x141050a47: sub r14, rsi
    r14 = v5653;

    // 0x141050a4a: add rdi, r14
    rdi = t115;

    // 0x141050a51: sub r14, rdi
    r14 = v5681;

    // 0x141050a5e: add r9, r14
    r9 = t116;

    // 0x141050a65: sub r14, r9
    r14 = v5701;

    // 0x141050a72: add r10, r14
    r10 = t117;

    // 0x141050a81: add rax, rdx
    rax = t118;

    // 0x141050a84: add rax, rsi
    rax = v5753;

    // 0x141050a87: add rax, rdi
    rax = v5761;

    // 0x141050a8a: add rax, r9
    rax = v5769;

    // 0x141050a8d: add rax, r10
    rax = v5777;

    // 0x141050a9a: add rdx, rax
    rdx = t119;

    // 0x141050a9d: add rdx, r8
    rdx = t120;

    // 0x141050aa7: pop rbp
    rbp = v2057;

    // 0x140c7fc29: mov rbp, rsp
    rbp = v5824;

    // 0x140c7fc33: mov rax, qword ptr [r12]
    rax = v5232;

    // 0x140c7fc3b: mov rax, qword ptr [r12 + 8]
    rax = v5330;

    // 0x140c7fc47: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c7fc50: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140c7fc58: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v5612;

    // 0x140c7fc95: mov r14, rcx
    r14 = v5945;

    // 0x140c7fca2: mov rdx, rcx
    rdx = v5951;

    // 0x140c7fcc1: imul rsi, r14
    rsi = v5971;

    // 0x140c7fccb: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x140c7fcd9: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140c7fce8: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140c7fcf4: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140c7fd03: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v5451;

    // 0x140c7fd12: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x140c7fd21: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x140c7fd30: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140c7fd38: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140c7fd44: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140c7fd4c: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x140c7fd5b: mov r10, qword ptr [r12 + 0x198]
    r10 = v5543;

    // 0x140c7fd6a: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v5562;

    // 0x140c7fda0: mov r10, rcx
    r10 = v5951;

    // 0x140c7fdb3: imul r11, r14
    r11 = v6197;

    // 0x140c7fdd8: mov r9, rcx
    r9 = v5951;

    // 0x140c7fdeb: imul r10, r14
    r10 = v6259;

    // 0x140c7fe10: mov r9, rcx
    r9 = v5951;

    // 0x140c7fe23: imul r10, r14
    r10 = v6321;

    // 0x140c7fe48: mov r9, rcx
    r9 = v5951;

    // 0x140c7fe5b: imul r10, r14
    r10 = v6383;

    // 0x140c7fe80: mov r9, rcx
    r9 = v5951;

    // 0x140c7fe93: imul r10, r14
    r10 = v6445;

    // 0x140c7feb8: mov r8, rcx
    r8 = v5951;

    // 0x140c7fecb: imul r9, r14
    r9 = v6507;

    // 0x140c7fef0: mov rdi, rcx
    rdi = v5951;

    // 0x140c7ff03: imul r8, r14
    r8 = v6569;

    // 0x140c7ff17: mov rax, qword ptr [rbp - 0x10]
    rax = v6096;

    // 0x140c7ff2c: mov rsi, rcx
    rsi = v5951;

    // 0x140c7ff3f: imul rdi, r14
    rdi = v6633;

    // 0x140c7ff43: mov r9, r14
    r9 = v5947;

    // 0x140c7ff81: mov r8, qword ptr [rbp - 0x38]
    r8 = v6029;

    // 0x140c7ff9f: imul r14, r9
    r14 = v6734;

    // 0x140c7ffb3: mov rsi, rcx
    rsi = v5951;

    // 0x140c7ffb9: mov r11, rax
    r11 = v6756;

    // 0x140c7fff7: imul rsi, r9
    rsi = v6834;

    // 0x140c7fffb: mov r13, r9
    r13 = v6645;

    // 0x140c80052: mov r10, rsi
    r10 = v6957;

    // 0x140c80097: mov rcx, rax
    rcx = v7031;

    // 0x140c8009a: imul rcx, r13
    rcx = v7039;

    // 0x140c800c7: mov rbx, r10
    rbx = v6959;

    // 0x140c800ce: imul rdi, r10
    rdi = v7072;

    // 0x140c800dc: add r9, rax
    r9 = v7129;

    // 0x140c80119: mov rax, rcx
    rax = v7195;

    // 0x140c80126: mov r10, qword ptr [rbp - 0x78]
    r10 = v5872;

    // 0x140c8012a: mov r11, r10
    r11 = v7207;

    // 0x140c8012d: xor r11, r8
    r11 = t121;

    // 0x140c80130: imul r11, r8
    r11 = t122;

    // 0x140c80134: mov rcx, r11
    rcx = v7218;

    // 0x140c80137: shr rcx, 0x3c
    rcx = t123;

    // 0x140c8013b: mov rdx, r11
    rdx = v7218;

    // 0x140c8013e: shr rdx, 0x20
    rdx = t124;

    // 0x140c80142: shr rdx, cl
    rdx = t125;

    // 0x140c80145: imul rsi, rbx
    rsi = v7177;

    // 0x140c80150: xor rdx, r11
    rdx = t126;

    // 0x140c80153: imul rdx, r8
    rdx = t127;

    // 0x140c80161: mov r11, r10
    r11 = v7207;

    // 0x140c80164: xor r11, rsi
    r11 = t128;

    // 0x140c80167: imul r11, rsi
    r11 = t129;

    // 0x140c8016b: mov rcx, r11
    rcx = v7292;

    // 0x140c8016e: shr rcx, 0x3c
    rcx = t130;

    // 0x140c80172: mov r8, r11
    r8 = v7292;

    // 0x140c80175: shr r8, 0x20
    r8 = t131;

    // 0x140c80179: shr r8, cl
    r8 = t132;

    // 0x140c8017c: xor r8, r11
    r8 = t133;

    // 0x140c8017f: imul r8, rsi
    r8 = t134;

    // 0x140c80183: xor r8, rdx
    r8 = t135;

    // 0x140c80190: mov r13, r10
    r13 = v7207;

    // 0x140c80193: xor r13, r11
    r13 = t136;

    // 0x140c80196: imul r13, r11
    r13 = t137;

    // 0x140c8019a: mov rcx, r13
    rcx = v7350;

    // 0x140c8019d: shr rcx, 0x3c
    rcx = t138;

    // 0x140c801a1: mov rsi, r13
    rsi = v7350;

    // 0x140c801a4: shr rsi, 0x20
    rsi = t139;

    // 0x140c801a8: shr rsi, cl
    rsi = t140;

    // 0x140c801b5: add rbx, r8
    rbx = t141;

    // 0x140c801b8: xor rsi, r13
    rsi = t142;

    // 0x140c801bb: imul rsi, r11
    rsi = t143;

    // 0x140c801bf: xor rsi, rdx
    rsi = t144;

    // 0x140c801cc: mov r11, r10
    r11 = v7207;

    // 0x140c801cf: xor r11, r8
    r11 = t145;

    // 0x140c801d2: imul r11, r8
    r11 = t146;

    // 0x140c801d6: mov rcx, r11
    rcx = v7418;

    // 0x140c801d9: shr rcx, 0x3c
    rcx = t147;

    // 0x140c801dd: mov r13, r11
    r13 = v7418;

    // 0x140c801e0: shr r13, 0x20
    r13 = t148;

    // 0x140c801e4: shr r13, cl
    r13 = t149;

    // 0x140c801f1: xor rcx, rsi
    rcx = t150;

    // 0x140c801f4: xor r13, r11
    r13 = t151;

    // 0x140c801f7: imul r13, r8
    r13 = t152;

    // 0x140c801fb: xor r13, rdx
    r13 = t153;

    // 0x140c80208: xor r8, r13
    r8 = t154;

    // 0x140c8022e: or r8, rcx
    r8 = t155;

    // 0x140c80231: sete r11b
    r11 = t156;

    // 0x140c8023f: mov rax, r10
    rax = v7207;

    // 0x140c80242: xor rax, r8
    rax = t157;

    // 0x140c80245: imul rax, r8
    rax = t158;

    // 0x140c80249: mov rcx, rax
    rcx = v7548;

    // 0x140c8024c: shr rcx, 0x3c
    rcx = t159;

    // 0x140c80250: mov r13, rax
    r13 = v7548;

    // 0x140c80253: shr r13, 0x20
    r13 = t160;

    // 0x140c80257: shr r13, cl
    r13 = t161;

    // 0x140c80264: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6861;

    // 0x140c8026f: xor r13, rax
    r13 = t162;

    // 0x140c80272: imul r13, r8
    r13 = t163;

    // 0x140c80276: xor r13, rdx
    r13 = t164;

    // 0x140c80288: sete cl
    rcx = t165;

    // 0x140c8028b: mov rdi, rcx
    rdi = v7627;

    // 0x140c80298: mov r8, r10
    r8 = v7207;

    // 0x140c8029b: xor r8, rdx
    r8 = t166;

    // 0x140c8029e: imul r8, rdx
    r8 = t167;

    // 0x140c802a2: mov rcx, r8
    rcx = v7642;

    // 0x140c802a5: shr rcx, 0x3c
    rcx = t168;

    // 0x140c802a9: mov rax, r8
    rax = v7642;

    // 0x140c802ac: shr rax, 0x20
    rax = t169;

    // 0x140c802b0: shr rax, cl
    rax = t170;

    // 0x140c802b3: and edi, r11d
    rdi = t171;

    // 0x140c802ba: xor rax, r8
    rax = t172;

    // 0x140c802bd: imul rax, rdx
    rax = t173;

    // 0x140c802cb: mov r8, r10
    r8 = v7207;

    // 0x140c802ce: mov r13, r10
    r13 = v7207;

    // 0x140c802d1: xor r8, rdx
    r8 = t174;

    // 0x140c802d4: imul r8, rdx
    r8 = t175;

    // 0x140c802d8: mov rcx, r8
    rcx = v7714;

    // 0x140c802db: shr rcx, 0x3c
    rcx = t176;

    // 0x140c802df: mov r10, r8
    r10 = v7714;

    // 0x140c802e2: shr r10, 0x20
    r10 = t177;

    // 0x140c802e6: shr r10, cl
    r10 = t178;

    // 0x140c802e9: xor r10, r8
    r10 = t179;

    // 0x140c802ec: imul r10, rdx
    r10 = t180;

    // 0x140c802f0: xor r10, rax
    r10 = t181;

    // 0x140c802fd: xor r8, r10
    r8 = t182;

    // 0x140c8030a: mov r11, r13
    r11 = v7705;

    // 0x140c8030d: xor r11, rdx
    r11 = t183;

    // 0x140c80310: imul r11, rdx
    r11 = t184;

    // 0x140c80314: mov rcx, r11
    rcx = v7781;

    // 0x140c80317: shr rcx, 0x3c
    rcx = t185;

    // 0x140c8031b: mov r10, r11
    r10 = v7781;

    // 0x140c8031e: shr r10, 0x20
    r10 = t186;

    // 0x140c80322: shr r10, cl
    r10 = t187;

    // 0x140c80325: xor r10, r11
    r10 = t188;

    // 0x140c80328: imul r10, rdx
    r10 = t189;

    // 0x140c8032c: xor r10, rax
    r10 = t190;

    // 0x140c80339: mov r11, r13
    r11 = v7705;

    // 0x140c8033c: mov r14, r13
    r14 = v7705;

    // 0x140c8033f: xor r11, rdx
    r11 = t191;

    // 0x140c80342: imul r11, rdx
    r11 = t192;

    // 0x140c80346: mov rcx, r11
    rcx = v7841;

    // 0x140c80349: shr rcx, 0x3c
    rcx = t193;

    // 0x140c8034d: mov r13, r11
    r13 = v7841;

    // 0x140c80350: shr r13, 0x20
    r13 = t194;

    // 0x140c80354: shr r13, cl
    r13 = t195;

    // 0x140c80361: xor rcx, r10
    rcx = t196;

    // 0x140c80364: or rcx, r8
    rcx = t197;

    // 0x140c80367: xor r13, r11
    r13 = t198;

    // 0x140c8036a: imul r13, rdx
    r13 = t199;

    // 0x140c8036e: xor r13, rax
    r13 = t200;

    // 0x140c8037b: xor rdx, r13
    rdx = t201;

    // 0x140c8037e: imul rbx, rdi
    rbx = t202;

    // 0x140c80382: mov r8, r15
    r8 = v5887;

    // 0x140c80393: mov r13, r15
    r13 = v5887;

    // 0x140c80396: mov r11, qword ptr [rbp - 0x28]
    r11 = v6645;

    // 0x140c803ab: sub r10, rbx
    r10 = t203;

    // 0x140c803ae: imul r10, rdi
    r10 = v7958;

    // 0x140c803b4: or rdx, rcx
    rdx = t204;

    // 0x140c803b7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7485;

    // 0x140c803bb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6997;

    // 0x140c803c3: sete dil
    rdi = t205;

    // 0x140c803c7: mov r8, rdi
    r8 = v7992;

    // 0x140c803d4: mov rsi, r14
    rsi = v7832;

    // 0x140c803d7: xor rsi, rdx
    rsi = t206;

    // 0x140c803da: imul rsi, rdx
    rsi = t207;

    // 0x140c803de: mov rcx, rsi
    rcx = v8007;

    // 0x140c803e1: shr rcx, 0x3c
    rcx = t208;

    // 0x140c803e5: mov rdi, rsi
    rdi = v8007;

    // 0x140c803e8: shr rdi, 0x20
    rdi = t209;

    // 0x140c803ec: shr rdi, cl
    rdi = t210;

    // 0x140c803f9: mov r14, qword ptr [rbp - 0x18]
    r14 = v7251;

    // 0x140c80401: and r8d, r11d
    r8 = t211;

    // 0x140c8040b: xor rdi, rsi
    rdi = t212;

    // 0x140c8040e: imul rdi, rdx
    rdi = t213;

    // 0x140c80412: xor rdi, rax
    rdi = t214;

    // 0x140c8041c: add r10, rbx
    r10 = t215;

    // 0x140c8041f: mov rax, rdi
    rax = v8081;

    // 0x140c80422: sub rax, r10
    rax = t216;

    // 0x140c8042f: add r15, rax
    r15 = t217;

    // 0x140c8044e: mov rsi, rcx
    rsi = v8129;

    // 0x140c80451: mov rdi, rcx
    rdi = v8129;

    // 0x140c80454: xor rsi, rax
    rsi = v8133;

    // 0x140c8045b: mov rcx, rsi
    rcx = v8146;

    // 0x140c80462: mov rdx, rsi
    rdx = v8146;

    // 0x140c8046c: imul r15, r8
    r15 = t218;

    // 0x140c80470: add r15, r10
    r15 = t219;

    // 0x140c80484: mov r9, rdi
    r9 = v8137;

    // 0x140c80487: xor rdi, rsi
    rdi = v8198;

    // 0x140c8048e: mov rcx, rdi
    rcx = v8209;

    // 0x140c80495: mov rax, rdi
    rax = v8209;

    // 0x140c804b3: mov r8, r9
    r8 = v8200;

    // 0x140c804b6: xor r8, rdi
    r8 = v8256;

    // 0x140c804bd: mov rcx, r8
    rcx = v8267;

    // 0x140c804c4: mov rsi, r8
    rsi = v8267;

    // 0x140c804db: mov r10, rcx
    r10 = v8298;

    // 0x140c804f9: mov rdi, r9
    rdi = v8200;

    // 0x140c80503: xor rdi, rdx
    rdi = v8336;

    // 0x140c8050a: mov rcx, rdi
    rcx = v8358;

    // 0x140c80511: mov r8, rdi
    r8 = v8358;

    // 0x140c80528: mov rsi, rcx
    rsi = v8389;

    // 0x140c80550: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6959;

    // 0x140c80556: mov r11, r13
    r11 = v7934;

    // 0x140c8056a: sub rbx, r15
    rbx = t220;

    // 0x140c80574: imul rbx, rcx
    rbx = v8473;

    // 0x140c80578: mov rcx, rsi
    rcx = v8396;

    // 0x140c8058b: mov rdi, rcx
    rdi = v8518;

    // 0x140c8059c: mov rsi, r9
    rsi = v8200;

    // 0x140c8059f: xor rsi, rdx
    rsi = v8538;

    // 0x140c805a6: mov rcx, rsi
    rcx = v8549;

    // 0x140c805ad: mov r10, rsi
    r10 = v8549;

    // 0x140c805c1: sub r10, r15
    r10 = t221;

    // 0x140c805c4: sub r10, rbx
    r10 = t222;

    // 0x140c805d1: mov r14, qword ptr [rbp - 0x88]
    r14 = v6016;

    // 0x140c805d8: mov rdx, r14
    rdx = v8614;

    // 0x140c805db: xor rdx, rax
    rdx = t223;

    // 0x140c805de: imul rdx, rax
    rdx = t224;

    // 0x140c805e2: mov rcx, rdx
    rcx = v8625;

    // 0x140c805e5: shr rcx, 0x3c
    rcx = t225;

    // 0x140c805e9: mov rsi, rdx
    rsi = v8625;

    // 0x140c805ec: shr rsi, 0x20
    rsi = t226;

    // 0x140c805f0: shr rsi, cl
    rsi = t227;

    // 0x140c805fd: add r8, r10
    r8 = t228;

    // 0x140c80600: xor rsi, rdx
    rsi = t229;

    // 0x140c80603: imul rsi, rax
    rsi = t230;

    // 0x140c80611: mov r10, r14
    r10 = v8614;

    // 0x140c80614: xor r10, rdx
    r10 = t231;

    // 0x140c80617: imul r10, rdx
    r10 = t232;

    // 0x140c8061b: mov rcx, r10
    rcx = v8686;

    // 0x140c8061e: shr rcx, 0x3c
    rcx = t233;

    // 0x140c80622: mov rax, r10
    rax = v8686;

    // 0x140c80625: shr rax, 0x20
    rax = t234;

    // 0x140c80629: shr rax, cl
    rax = t235;

    // 0x140c8062c: xor rax, r10
    rax = t236;

    // 0x140c8062f: imul rax, rdx
    rax = t237;

    // 0x140c80633: xor rax, rsi
    rax = t238;

    // 0x140c80640: mov r10, r14
    r10 = v8614;

    // 0x140c80643: xor r10, rdx
    r10 = t239;

    // 0x140c80646: imul r10, rdx
    r10 = t240;

    // 0x140c8064a: mov rcx, r10
    rcx = v8744;

    // 0x140c8064d: shr rcx, 0x3c
    rcx = t241;

    // 0x140c80651: mov r13, r10
    r13 = v8744;

    // 0x140c80654: shr r13, 0x20
    r13 = t242;

    // 0x140c80658: shr r13, cl
    r13 = t243;

    // 0x140c80665: xor rcx, rax
    rcx = t244;

    // 0x140c80668: xor r13, r10
    r13 = t245;

    // 0x140c8066b: imul r13, rdx
    r13 = t246;

    // 0x140c8066f: xor r13, rsi
    r13 = t247;

    // 0x140c8067c: xor rax, r13
    rax = t248;

    // 0x140c8067f: or rax, rcx
    rax = t249;

    // 0x140c8068c: mov r10, r14
    r10 = v8614;

    // 0x140c8068f: xor r10, rdx
    r10 = t250;

    // 0x140c80692: imul r10, rdx
    r10 = t251;

    // 0x140c80696: mov rcx, r10
    rcx = v8827;

    // 0x140c80699: shr rcx, 0x3c
    rcx = t252;

    // 0x140c8069d: mov r13, r10
    r13 = v8827;

    // 0x140c806a0: shr r13, 0x20
    r13 = t253;

    // 0x140c806a4: shr r13, cl
    r13 = t254;

    // 0x140c806a7: xor r13, r10
    r13 = t255;

    // 0x140c806aa: imul r13, rdx
    r13 = t256;

    // 0x140c806ae: xor r13, rsi
    r13 = t257;

    // 0x140c806bb: xor rcx, r13
    rcx = t258;

    // 0x140c806c5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6927;

    // 0x140c806cc: lea r10, [rbx + r8]
    r10 = v8494;

    // 0x140c806d0: add r10, r15
    r10 = t259;

    // 0x140c806dd: sub rdx, r10
    rdx = t260;

    // 0x140c806ef: or rcx, rax
    rcx = t261;

    // 0x140c806f2: sete r11b
    r11 = t262;

    // 0x140c80700: xor r14, r9
    r14 = t263;

    // 0x140c80703: imul r14, r9
    r14 = t264;

    // 0x140c80707: mov rcx, r14
    rcx = v8960;

    // 0x140c8070a: shr rcx, 0x3c
    rcx = t265;

    // 0x140c8070e: mov r13, r14
    r13 = v8960;

    // 0x140c80711: shr r13, 0x20
    r13 = t266;

    // 0x140c80715: shr r13, cl
    r13 = t267;

    // 0x140c8071b: xor r13, r14
    r13 = t268;

    // 0x140c8071e: imul r13, r9
    r13 = t269;

    // 0x140c80722: xor r13, rsi
    r13 = t270;

    // 0x140c80725: sub r13, r15
    r13 = t271;

    // 0x140c80728: sub r13, rbx
    r13 = t272;

    // 0x140c8072b: sub r13, r8
    r13 = v9022;

    // 0x140c8072e: sub r13, rdx
    r13 = v9030;

    // 0x140c8073b: add rax, r13
    rax = t273;

    // 0x140c8073e: add r10, qword ptr [rbp - 0x40]
    r10 = t274;

    // 0x140c80742: add r10, rdx
    r10 = v9056;

    // 0x140c8074f: add rcx, r10
    rcx = t275;

    // 0x140c80756: mov rbx, r11
    rbx = v8989;

    // 0x140c80759: add rcx, rax
    rcx = v9074;

    // 0x140c8075c: mov r11, rcx
    r11 = v9088;

    // 0x140c80770: mov r13, qword ptr [rbp - 0x60]
    r13 = v7934;

    // 0x140c80791: mov rax, qword ptr [rbp - 0xb0]
    rax = v5859;

    // 0x140c80798: sub rax, rdx
    rax = t276;

    // 0x140c807a5: add rax, rsi
    rax = t277;

    // 0x140c807a8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7938;

    // 0x140c807ac: or rdi, qword ptr [rbp - 0x68]
    rdi = t278;

    // 0x140c807b0: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8052;

    // 0x140c807b7: or rdi, r10
    rdi = t279;

    // 0x140c807ba: imul rdi, rax
    rdi = t280;

    // 0x140c807be: mov r9, qword ptr [rbp - 0x80]
    r9 = v7485;

    // 0x140c807c5: add rdx, rdi
    rdx = t281;

    // 0x140c807c8: sub rcx, rdx
    rcx = t282;

    // 0x140c807cb: add rcx, rsi
    rcx = t283;

    // 0x140c807ce: sub rax, rdi
    rax = t284;

    // 0x140c807d1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8518;

    // 0x140c807d5: or rsi, qword ptr [rbp - 0x30]
    rsi = v8481;

    // 0x140c807dd: imul rcx, rsi
    rcx = v9206;

    // 0x140c807e1: sub rax, rcx
    rax = t285;

    // 0x140c807e4: add rcx, rdx
    rcx = t286;

    // 0x140c807f1: add rdx, rcx
    rdx = t287;

    // 0x140c807f4: mov r15, rbx
    r15 = v9086;

    // 0x140c807f7: mov r14, rbx
    r14 = v9086;

    // 0x140c807fe: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8918;

    // 0x140c80802: or r15, rbx
    r15 = v9287;

    // 0x140c80815: add rdx, rax
    rdx = v9264;

    // 0x140c8081f: mov r8, qword ptr [rbp - 0x78]
    r8 = v5872;

    // 0x140c80823: sub r8, r9
    r8 = v9339;

    // 0x140c8083d: mov r12, qword ptr [rbp - 0xc8]
    r12 = v5383;

    // 0x140c8084d: setne dl
    rdx = t288;

    // 0x140c80850: or dl, sil
    rdx = t288;

    // 0x140c80853: and dl, al
    rdx = t289;

    // 0x140c80858: or rax, r15
    rax = v9289;

    // 0x140c8085f: mov rdx, r8
    rdx = v9341;

    // 0x140c80866: add rdx, r9
    rdx = v9317;

    // 0x140c80889: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6029;

    // 0x140c80894: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5915;

    // 0x140c80898: or rsi, rcx
    rsi = v9353;

    // 0x140c8089b: mov rcx, rsi
    rcx = v9489;

    // 0x140c8089e: mov r8, rsi
    r8 = v9489;

    // 0x140c808a1: or rcx, rbx
    rcx = v9287;

    // 0x140c808a4: or rcx, r14
    rcx = v9274;

    // 0x140c808a7: or rcx, r10
    rcx = v9168;

    // 0x140c808aa: mov r9, qword ptr [rbp - 0x18]
    r9 = v9224;

    // 0x140c808ae: or rcx, r9
    rcx = t290;

    // 0x140c808b1: imul rcx, rdx
    rcx = t291;

    // 0x140c808d0: add rsi, rcx
    rsi = t292;

    // 0x140c808e5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6016;

    // 0x140c808ec: sub rsi, rdx
    rsi = t293;

    // 0x140c808f9: add rcx, rsi
    rcx = t294;

    // 0x140c808fc: mov rsi, r8
    rsi = v9498;

    // 0x140c808ff: or rsi, r10
    rsi = v9168;

    // 0x140c80906: mov r11, r10
    r11 = v9168;

    // 0x140c80909: imul rsi, rcx
    rsi = t295;

    // 0x140c8090d: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6880;

    // 0x140c80917: sub rdi, rsi
    rdi = t296;

    // 0x140c80924: add r8, rdi
    r8 = t297;

    // 0x140c80927: sub rcx, rsi
    rcx = t298;

    // 0x140c8092a: add rsi, rdx
    rsi = t299;

    // 0x140c8092d: imul r8, r9
    r8 = v9644;

    // 0x140c80931: sub rcx, r8
    rcx = t300;

    // 0x140c80934: add rsi, r8
    rsi = t301;

    // 0x140c80941: add rdx, rsi
    rdx = t302;

    // 0x140c80948: add rdx, rcx
    rdx = v9690;

    // 0x140c8094b: mov r10, r12
    r10 = v9376;

    // 0x140c80963: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6042;

    // 0x140c8096a: sub rsi, rcx
    rsi = t303;

    // 0x140c80977: add rdx, rsi
    rdx = t304;

    // 0x140c8098b: add rax, rdx
    rax = v9752;

    // 0x140c80996: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6055;

    // 0x140c8099d: mov rax, rcx
    rax = v9785;

    // 0x140c809b4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6150;

    // 0x140c809c2: mov r8, qword ptr [rbp - 0x110]
    r8 = v6124;

    // 0x140c809cc: imul rcx, rdx
    rcx = v9836;

    // 0x140c809e1: mov r14, qword ptr [rbp - 0x68]
    r14 = v7672;

    // 0x140c809e5: mov rcx, r14
    rcx = v9862;

    // 0x140c809e8: imul rcx, rax
    rcx = t305;

    // 0x140c809ec: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6796;

    // 0x140c809fa: sub rsi, rcx
    rsi = t306;

    // 0x140c809fd: add rdi, rsi
    rdi = v9880;

    // 0x140c80a00: mov r9, qword ptr [rbp - 0x70]
    r9 = v7938;

    // 0x140c80a04: imul rdi, r9
    rdi = v9888;

    // 0x140c80a08: sub rax, rcx
    rax = t307;

    // 0x140c80a0b: sub rax, rdi
    rax = t308;

    // 0x140c80a0e: add rsi, qword ptr [rbp - 0xe0]
    rsi = v9880;

    // 0x140c80a15: add rcx, qword ptr [rbp - 0x98]
    rcx = t309;

    // 0x140c80a1c: sub r8, qword ptr [rbp - 0x40]
    r8 = t310;

    // 0x140c80a2a: add r13, r8
    r13 = t311;

    // 0x140c80a37: mov r8, r14
    r8 = v9862;

    // 0x140c80a3a: imul rbx, r14
    rbx = t312;

    // 0x140c80a48: imul r14, r8
    r14 = t313;

    // 0x140c80a4c: or r8, qword ptr [rbp - 0x10]
    r8 = v9954;

    // 0x140c80a50: or r8, r9
    r8 = t314;

    // 0x140c80a5d: add r12, r14
    r12 = t315;

    // 0x140c80a60: imul r12, r9
    r12 = v9982;

    // 0x140c80a64: or r8, qword ptr [rbp - 0x20]
    r8 = v9973;

    // 0x140c80a68: or r8, r11
    r8 = t316;

    // 0x140c80a6b: imul r13, r11
    r13 = t317;

    // 0x140c80a6f: sub r14, r12
    r14 = t318;

    // 0x140c80a7c: add r9, r14
    r9 = t319;

    // 0x140c80a7f: imul r9, r11
    r9 = t320;

    // 0x140c80a83: imul r11, rax
    r11 = t321;

    // 0x140c80a87: sub rsi, r11
    rsi = t322;

    // 0x140c80a8a: sub rsi, rdi
    rsi = t323;

    // 0x140c80a8d: add rcx, rdi
    rcx = t324;

    // 0x140c80a90: sub rax, r11
    rax = t325;

    // 0x140c80a93: add rcx, r11
    rcx = t326;

    // 0x140c80a96: mov r15, qword ptr [rbp - 0x18]
    r15 = v9224;

    // 0x140c80a9a: imul rsi, r15
    rsi = v10046;

    // 0x140c80a9e: sub rax, rsi
    rax = t327;

    // 0x140c80aa1: add rcx, rsi
    rcx = t328;

    // 0x140c80aa9: add rcx, rax
    rcx = v10092;

    // 0x140c80ab3: mov rax, qword ptr [rbp - 0xb0]
    rax = v5859;

    // 0x140c80aba: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6068;

    // 0x140c80ac1: sub rcx, rax
    rcx = t329;

    // 0x140c80ac4: or r8, r15
    r8 = t330;

    // 0x140c80ac7: imul rcx, r8
    rcx = t331;

    // 0x140c80acb: add rcx, rax
    rcx = t332;

    // 0x140c80adf: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7934;

    // 0x140c80ae6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6081;

    // 0x140c80aed: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5885;

    // 0x140c80af4: sub rcx, r11
    rcx = t333;

    // 0x140c80af7: sub rcx, rax
    rcx = t334;

    // 0x140c80afa: mov rsi, rcx
    rsi = v10188;

    // 0x140c80b07: add rcx, rsi
    rcx = t335;

    // 0x140c80b0a: imul rcx, r8
    rcx = t336;

    // 0x140c80b1e: add rsi, rcx
    rsi = t337;

    // 0x140c80b28: mov r11, qword ptr [rbp - 0x130]
    r11 = v6111;

    // 0x140c80b2f: mov rax, r11
    rax = v10249;

    // 0x140c80b32: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6137;

    // 0x140c80b39: sub rax, rdi
    rax = t338;

    // 0x140c80b3c: imul rax, qword ptr [rbp - 0x50]
    rax = v10255;

    // 0x140c80b4b: mov rsi, rdi
    rsi = v10253;

    // 0x140c80b52: imul rcx, rax
    rcx = t339;

    // 0x140c80b56: add rcx, rsi
    rcx = t340;

    // 0x140c80b66: add r11, rcx
    r11 = t341;

    // 0x140c80b69: add rsi, rcx
    rsi = t342;

    // 0x140c80b6c: mov r8, qword ptr [rbp - 0x48]
    r8 = v9600;

    // 0x140c80b70: imul r8, r11
    r8 = t343;

    // 0x140c80b74: sub rsi, r8
    rsi = t344;

    // 0x140c80b81: add rcx, rsi
    rcx = t345;

    // 0x140c80b84: imul rcx, r15
    rcx = v10328;

    // 0x140c80b88: sub r11, r8
    r11 = t346;

    // 0x140c80b8b: sub r11, rcx
    r11 = t347;

    // 0x140c80b93: add rax, rdi
    rax = t348;

    // 0x140c80ba0: imul rsi, rax
    rsi = t349;

    // 0x140c80ba4: add rsi, r8
    rsi = t350;

    // 0x140c80ba7: add rsi, rcx
    rsi = t351;

    // 0x140c80baa: add rsi, r11
    rsi = v10382;

    // 0x140c80bbe: sub rax, r13
    rax = t352;

    // 0x140c80bc1: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5846;

    // 0x140c80bc5: add r13, rsi
    r13 = t353;

    // 0x140c80bd2: add rcx, r13
    rcx = t354;

    // 0x140c80bd5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8918;

    // 0x140c80bdd: add rcx, rax
    rcx = v10431;

    // 0x140c80bf1: add rax, rsi
    rax = t355;

    // 0x140c80bf4: add rax, qword ptr [rbp - 0xe8]
    rax = t356;

    // 0x140c80c02: sub r14, r9
    r14 = t357;

    // 0x140c80c0f: add rax, r14
    rax = t358;

    // 0x140c80c12: imul rax, qword ptr [rbp - 0x30]
    rax = v10503;

    // 0x140c80c17: sub r14, rax
    r14 = t359;

    // 0x140c80c24: add rcx, r14
    rcx = t360;

    // 0x140c80c2c: sub r14, rcx
    r14 = v10515;

    // 0x140c80c39: add rsi, r14
    rsi = t361;

    // 0x140c80c40: sub r14, rsi
    r14 = v10537;

    // 0x140c80c4d: add rdi, r14
    rdi = t362;

    // 0x140c80c55: add rbx, qword ptr [rbp - 0x38]
    rbx = t363;

    // 0x140c80c59: add rbx, r12
    rbx = t364;

    // 0x140c80c5c: add rbx, r9
    rbx = t365;

    // 0x140c80c5f: add rbx, rax
    rbx = t366;

    // 0x140c80c62: add rbx, rcx
    rbx = v10605;

    // 0x140c80c65: add rbx, rsi
    rbx = v10613;

    // 0x140c80c68: add rbx, rdi
    rbx = v10621;

    // 0x140c80c75: add rax, rbx
    rax = t367;

    // 0x140c80c78: add rax, qword ptr [rbp - 0xd8]
    rax = t368;

    // 0x140c80c7f: mov r12, r10
    r12 = v9710;

    // 0x140c80c89: pop rbp
    rbp = v5819;

    // 0x140401cf7: mov rsp, r12
    rsp = v10655;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9324;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9442;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9550;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9702;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9766;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10104;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10146;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10230;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10390;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v10715;

    // 0x14038d0c9: pop rax
    rax = v10983;

    // 0x14038d18b: pop rbx
    rbx = v10733;

    // 0x14038d18c: pop rax
    rax = v11030;

    // 0x142b25395: mov rax, qword ptr [r12]
    rax = v11379;

    // 0x1427655f0: mov rbp, rsp
    rbp = v11505;

    // 0x1427655f3: sub rsp, 0x420
    rsp = 0x7fff001fea00;

    // 0x1427655fa: mov rax, qword ptr [r12]
    rax = v11412;

    // 0x142765605: mov rax, qword ptr [r12 + 8]
    rax = v10683;

    // 0x142765611: mov rax, qword ptr [r12 + 0x30]
    rax = v10689;

    // 0x14276561d: mov r8, qword ptr [r12 + 0x100]
    r8 = v10719;

    // 0x142765625: mov rdx, qword ptr [r12 + 0x1ac]
    rdx = v11466;

    // 0x142765634: mov rax, rsi
    rax = v11570;

    // 0x142765637: mov r10, rsi
    r10 = v11570;

    // 0x14276563a: sub rax, r8
    rax = t369;

    // 0x14276568f: mov rcx, rsi
    rcx = v11670;

    // 0x142765692: mov r11, rsi
    r11 = v11670;

    // 0x142765695: imul rcx, rax
    rcx = v11576;

    // 0x142765699: mov rsi, qword ptr [r12 + 0x88]
    rsi = v10703;

    // 0x1427656a8: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v11017;

    // 0x1427656b7: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v11092;

    // 0x1427656bf: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v11108;

    // 0x1427656cb: mov rsi, qword ptr [r12 + 0x120]
    rsi = v10725;

    // 0x1427656da: mov rsi, qword ptr [r12 + 0x150]
    rsi = v11105;

    // 0x1427656e9: mov rbx, qword ptr [r12 + 0x158]
    rbx = v10735;

    // 0x14276570f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v10739;

    // 0x142765748: mov rsi, qword ptr [r12 + 0x19c]
    rsi = v11438;

    // 0x142765757: mov rsi, qword ptr [r12 + 0x1a4]
    rsi = v11451;

    // 0x142765766: movdqu xmm0, xmmword ptr [rcx + r8]
    zmm0 = 0x0;

    // 0x142765776: mov rsi, rdx
    rsi = v11568;

    // 0x14276577c: sub rax, rcx
    rax = t370;

    // 0x142765789: add rdx, rax
    rdx = t371;

    // 0x14276578c: imul rdx, r11
    rdx = v11876;

    // 0x142765790: add rcx, r8
    rcx = t372;

    // 0x142765793: add rcx, rdx
    rcx = t373;

    // 0x1427657b3: mov r9, rsi
    r9 = v11857;

    // 0x1427657bd: mov rcx, r10
    rcx = v11574;

    // 0x1427657c3: mov rdx, rcx
    rdx = v11939;

    // 0x1427657d6: imul rsi, r11
    rsi = v11959;

    // 0x1427657da: mov r13, r11
    r13 = v11674;

    // 0x1427657e7: mov r8, rdi
    r8 = v11706;

    // 0x14276582a: mov rcx, r9
    rcx = v12046;

    // 0x142765831: mov rsi, rcx
    rsi = v12050;

    // 0x142765840: mov rcx, r11
    rcx = v12070;

    // 0x142765853: mov rsi, r9
    rsi = v12046;

    // 0x14276586d: mov rsi, r9
    rsi = v12046;

    // 0x14276588e: mov rsi, r9
    rsi = v12046;

    // 0x1427658a0: or rcx, rsi
    rcx = v12214;

    // 0x1427658a3: mov rsi, r11
    rsi = v12070;

    // 0x1427658c6: or rcx, rsi
    rcx = v12259;

    // 0x1427658e3: or rcx, rsi
    rcx = v12284;

    // 0x1427658e6: mov rsi, r9
    rsi = v12046;

    // 0x1427658ed: mov r15, rsi
    r15 = v12309;

    // 0x1427658f0: mov r10, rsi
    r10 = v12309;

    // 0x1427658fe: or r15, rcx
    r15 = v12300;

    // 0x142765901: imul rdx, r13
    rdx = v12036;

    // 0x14276590f: mov rdi, r15
    rdi = v12338;

    // 0x142765912: mov r13, r15
    r13 = v12338;

    // 0x142765915: xor rdi, rsi
    rdi = v12349;

    // 0x14276591c: mov rcx, rdi
    rcx = v12362;

    // 0x142765923: mov r15, rdi
    r15 = v12362;

    // 0x142765944: mov rsi, r13
    rsi = v12353;

    // 0x142765947: xor rsi, rdx
    rsi = v12418;

    // 0x14276594e: mov rcx, rsi
    rcx = v12429;

    // 0x142765955: mov rdi, rsi
    rdi = v12429;

    // 0x14276596a: sub rbx, rcx
    rbx = t374;

    // 0x142765974: mov rcx, r9
    rcx = v12046;

    // 0x142765982: mov rcx, r9
    rcx = v12046;

    // 0x142765989: mov r8, rcx
    r8 = v12512;

    // 0x142765993: mov rcx, r9
    rcx = v12046;

    // 0x1427659ad: mov rdx, r10
    rdx = v12318;

    // 0x1427659f3: mov rsi, r13
    rsi = v12353;

    // 0x1427659f6: xor rsi, rdx
    rsi = v12640;

    // 0x1427659fd: mov rcx, rsi
    rcx = v12662;

    // 0x142765a04: mov rdi, rsi
    rdi = v12662;

    // 0x142765a0b: shr rdi, cl
    rdi = v12677;

    // 0x142765a18: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x142765a4c: mov rdi, rdx
    rdi = v12761;

    // 0x142765a60: mov rax, r13
    rax = v12353;

    // 0x142765a63: xor rax, rsi
    rax = v12776;

    // 0x142765a6a: mov rcx, rax
    rcx = v12787;

    // 0x142765a71: mov rdx, rax
    rdx = v12787;

    // 0x142765add: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x142765ae2: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x142765afa: mov rax, rdx
    rax = v12982;

    // 0x142765afd: mov rdi, rdx
    rdi = v12982;

    // 0x142765b0b: or r11, rax
    r11 = v12999;

    // 0x142765b24: mov r13, r8
    r13 = v12968;

    // 0x142765b6c: or r11, r8
    r11 = v13148;

    // 0x142765bcb: or r11, rax
    r11 = v13311;

    // 0x142765bdf: mov rax, rcx
    rax = v13360;

    // 0x142765be2: mov rsi, rcx
    rsi = v13360;

    // 0x142765bfd: or r11, rax
    r11 = v13377;

    // 0x142765c4a: or r11, rsi
    r11 = v13504;

    // 0x142765ca5: or r11, rax
    r11 = v13670;

    // 0x142765cad: mov rax, rcx
    rax = v13693;

    // 0x142765cb0: mov r14, rcx
    r14 = v13693;

    // 0x142765cc3: mov r10, rdi
    r10 = v13717;

    // 0x142765cd4: mov rax, r9
    rax = v13738;

    // 0x142765ce8: or r11, rax
    r11 = v13742;

    // 0x142765ceb: mov rcx, r15
    rcx = v12972;

    // 0x142765cf2: mov rsi, r15
    rsi = v12972;

    // 0x142765d01: mov rbx, r13
    rbx = v13054;

    // 0x142765d25: mov rdx, rdi
    rdx = v13717;

    // 0x142765d79: or r11, r8
    r11 = v13970;

    // 0x142765d82: mov rax, qword ptr [rbp - 0x38]
    rax = v12972;

    // 0x142765d8e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v13693;

    // 0x142765d99: mov r8, qword ptr [rbp - 0x30]
    r8 = v13054;

    // 0x142765def: or r11, rax
    r11 = v14148;

    // 0x142765df8: mov rax, rdx
    rax = v14179;

    // 0x142765dfb: mov r9, rdx
    r9 = v14179;

    // 0x142765e16: or r11, rax
    r11 = v14196;

    // 0x142765e36: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v13845;

    // 0x142765e61: or r11, rax
    r11 = v14307;

    // 0x142765e6d: mov rax, rdi
    rax = v14274;

    // 0x142765eb0: or r11, rax
    r11 = v14457;

    // 0x142765ebd: mov rdx, r11
    rdx = v14473;

    // 0x142765ec0: xor rdx, rax
    rdx = v14480;

    // 0x142765ec7: mov rcx, rdx
    rcx = v14491;

    // 0x142765ece: mov rsi, rdx
    rsi = v14491;

    // 0x142765edf: mov rdi, rsi
    rdi = v14527;

    // 0x142765eec: mov rdx, r11
    rdx = v14473;

    // 0x142765eef: xor rdx, rax
    rdx = v14533;

    // 0x142765ef6: mov rcx, rdx
    rcx = v14544;

    // 0x142765efd: mov rsi, rdx
    rsi = v14544;

    // 0x142765f11: mov r8, rdi
    r8 = v14531;

    // 0x142765f44: mov rdx, r11
    rdx = v14473;

    // 0x142765f4e: xor rdx, rax
    rdx = v14641;

    // 0x142765f55: mov rcx, rdx
    rcx = v14663;

    // 0x142765f5c: mov rsi, rdx
    rsi = v14663;

    // 0x142765f6d: mov r9, qword ptr [rbp - 0x20]
    r9 = v13015;

    // 0x142765fae: xor r11, rax
    r11 = v14778;

    // 0x142765fb5: mov rcx, r11
    rcx = v14787;

    // 0x142765fbc: mov rsi, r11
    rsi = v14787;

    // 0x142766006: mov rdx, qword ptr [rbp - 0x30]
    rdx = v13054;

    // 0x142766015: mov r9, qword ptr [rbp - 0x28]
    r9 = v13717;

    // 0x14276601f: mov rax, qword ptr [rbp - 0x38]
    rax = v12972;

    // 0x14276602b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13693;

    // 0x142766043: mov r8, rdx
    r8 = v14907;

    // 0x14276604f: mov r15, r9
    r15 = v14925;

    // 0x142766057: mov r14, rax
    r14 = v14936;

    // 0x142766065: mov r9, rcx
    r9 = v14954;

    // 0x1427660b3: mov r12, r9
    r12 = v15037;

    // 0x1427660ea: mov r9, r8
    r9 = v14990;

    // 0x1427660f9: mov r8, r15
    r8 = v15008;

    // 0x142766106: mov rbx, r14
    rbx = v15019;

    // 0x142766133: mov r13, r9
    r13 = v15299;

    // 0x142766145: mov rdi, r14
    rdi = v15019;

    // 0x142766150: mov r11, r12
    r11 = v15179;

    // 0x1427661a0: mov r9, r8
    r9 = v15317;

    // 0x1427661b2: mov rdi, r11
    rdi = v15456;

    // 0x1427661f9: mov r9, qword ptr [rbp - 0x60]
    r9 = v12070;

    // 0x1427662d5: mov r12, r11
    r12 = v15456;

    // 0x14276637b: mov rcx, rdx
    rcx = v16423;

    // 0x14276637e: mov rdi, rdx
    rdi = v16423;

    // 0x14276638c: or rsi, rcx
    rsi = v16440;

    // 0x1427663ac: mov rdi, qword ptr [rbp - 0x70]
    rdi = v15438;

    // 0x1427663b6: mov r9, rdi
    r9 = v16512;

    // 0x1427663d8: or rsi, rdi
    rsi = v16551;

    // 0x142766434: or rsi, rax
    rsi = v16696;

    // 0x14276643c: mov r8, qword ptr [rbp - 0x60]
    r8 = v12070;

    // 0x142766446: mov rax, rdi
    rax = v16733;

    // 0x14276645a: or rsi, rax
    rsi = v16737;

    // 0x142766470: mov r11, r8
    r11 = v16723;

    // 0x1427664b2: or rsi, r8
    rsi = v16875;

    // 0x14276650e: or rsi, rax
    rsi = v17041;

    // 0x142766521: mov rcx, rdx
    rcx = v17078;

    // 0x142766524: mov rdi, rdx
    rdi = v17078;

    // 0x14276653f: or rsi, rcx
    rsi = v17095;

    // 0x142766596: or rsi, rdi
    rsi = v17221;

    // 0x1427665e7: or rsi, rax
    rsi = v17354;

    // 0x1427665ea: mov r13, qword ptr [rbp - 0x38]
    r13 = v12972;

    // 0x1427665ee: mov rax, r13
    rax = v17377;

    // 0x1427665f5: mov r15, qword ptr [rbp - 0x30]
    r15 = v13054;

    // 0x1427665f9: mov r9, r15
    r9 = v17388;

    // 0x142766608: mov rax, rdx
    rax = v17409;

    // 0x14276660b: mov rdi, rdx
    rdi = v17409;

    // 0x142766626: or rsi, rax
    rsi = v17426;

    // 0x14276662f: mov rax, r13
    rax = v17377;

    // 0x14276663b: mov r8, r15
    r8 = v17388;

    // 0x14276667c: or rsi, rdi
    rsi = v17562;

    // 0x142766684: mov rdi, r13
    rdi = v17377;

    // 0x14276668b: mov r10, r15
    r10 = v17388;

    // 0x1427666d7: or rsi, rax
    rsi = v17713;

    // 0x1427666e4: mov rdx, rsi
    rdx = v17729;

    // 0x1427666e7: xor rdx, rax
    rdx = v17736;

    // 0x1427666ee: mov rcx, rdx
    rcx = v17747;

    // 0x1427666f5: mov rdi, rdx
    rdi = v17747;

    // 0x142766706: mov r8, rdi
    r8 = v17783;

    // 0x142766713: mov rdx, rsi
    rdx = v17729;

    // 0x142766716: xor rdx, rax
    rdx = v17789;

    // 0x14276671d: mov rcx, rdx
    rcx = v17800;

    // 0x142766724: mov rdi, rdx
    rdi = v17800;

    // 0x142766738: mov r10, r8
    r10 = v17787;

    // 0x142766768: mov rax, rsi
    rax = v17729;

    // 0x142766772: xor rax, r8
    rax = v17897;

    // 0x142766779: mov rcx, rax
    rcx = v17919;

    // 0x142766780: mov rdx, rax
    rdx = v17919;

    // 0x14276678d: mov r9, qword ptr [rbp - 0x20]
    r9 = v14889;

    // 0x1427667d0: xor rsi, rax
    rsi = v18034;

    // 0x1427667d7: mov rcx, rsi
    rcx = v18043;

    // 0x1427667de: mov rdi, rsi
    rdi = v18043;

    // 0x142766825: mov rax, r13
    rax = v17377;

    // 0x142766833: mov r14, r12
    r14 = v16138;

    // 0x142766836: mov rax, r12
    rax = v16138;

    // 0x142766843: mov rdx, r15
    rdx = v17388;

    // 0x142766846: mov rcx, r15
    rcx = v17388;

    // 0x142766854: mov r12, qword ptr [rbp - 0x28]
    r12 = v13717;

    // 0x142766858: mov r9, r12
    r9 = v18225;

    // 0x142766865: mov rcx, r13
    rcx = v17377;

    // 0x142766868: mov r15, r13
    r15 = v17377;

    // 0x142766873: mov rcx, r14
    rcx = v18183;

    // 0x142766876: mov r13, r14
    r13 = v18183;

    // 0x142766884: mov rsi, rdx
    rsi = v18203;

    // 0x142766887: mov r11, rdx
    r11 = v18203;

    // 0x142766895: mov rdx, r12
    rdx = v18225;

    // 0x142766898: mov r14, r12
    r14 = v18225;

    // 0x1427668c8: mov rax, r15
    rax = v18254;

    // 0x1427668d6: mov rax, r13
    rax = v18276;

    // 0x1427668dd: mov rsi, r11
    rsi = v18296;

    // 0x1427668e8: mov r11, r12
    r11 = v18225;

    // 0x142766927: mov rax, r15
    rax = v18254;

    // 0x142766935: mov rax, r13
    rax = v18276;

    // 0x142766943: mov rdx, rsi
    rdx = v18439;

    // 0x142766951: mov rdi, r14
    rdi = v18318;

    // 0x142766976: mov r10, r15
    r10 = v18254;

    // 0x142766979: mov r9, r15
    r9 = v18254;

    // 0x142766980: mov r15, r13
    r15 = v18276;

    // 0x14276698d: mov rax, rsi
    rax = v18439;

    // 0x14276699b: mov rdx, r14
    rdx = v18318;

    // 0x1427669e4: mov rax, r9
    rax = v18687;

    // 0x1427669f2: mov rdi, r13
    rdi = v18276;

    // 0x1427669f9: mov rax, rsi
    rax = v18439;

    // 0x142766a07: mov r9, r14
    r9 = v18318;

    // 0x142766b12: mov rax, r14
    rax = v18318;

    // 0x142766b19: mov r9, r13
    r9 = v18276;

    // 0x142766b40: mov rax, rsi
    rax = v18439;

    // 0x142766b4d: mov r12, qword ptr [rbp - 0x38]
    r12 = v12972;

    // 0x142766b51: mov r15, r12
    r15 = v19452;

    // 0x142766bfa: mov r15, qword ptr [rbp - 0x60]
    r15 = v12070;

    // 0x142766c09: mov rcx, rdi
    rcx = v19731;

    // 0x142766c10: or r11, rcx
    r11 = v19735;

    // 0x142766c5f: or r11, r8
    r11 = v19867;

    // 0x142766cba: or r11, rax
    r11 = v20033;

    // 0x142766cbd: mov rax, qword ptr [rbp - 0x218]
    rax = v18207;

    // 0x142766cc6: mov r8, qword ptr [rbp - 0x110]
    r8 = v18165;

    // 0x142766cd3: mov rax, rdx
    rax = v20061;

    // 0x142766cd6: mov rdi, rdx
    rdi = v20061;

    // 0x142766cf1: or r11, rax
    r11 = v20078;

    // 0x142766cfa: mov r9, qword ptr [rbp - 0x108]
    r9 = v18298;

    // 0x142766d27: mov r8, qword ptr [rbp - 0x70]
    r8 = v18256;

    // 0x142766d45: or r11, rdi
    r11 = v20209;

    // 0x142766d85: mov rax, qword ptr [rbp - 0x78]
    rax = v18441;

    // 0x142766d9c: or r11, rax
    r11 = v20344;

    // 0x142766d9f: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v18573;

    // 0x142766da6: mov rax, qword ptr [rbp - 0x208]
    rax = v18611;

    // 0x142766db3: mov rax, rcx
    rax = v20370;

    // 0x142766db6: mov rdx, rcx
    rdx = v20370;

    // 0x142766dd1: or r11, rax
    r11 = v20387;

    // 0x142766dd4: mov rcx, rdi
    rcx = v20358;

    // 0x142766de5: mov rax, rcx
    rax = v20420;

    // 0x142766e00: mov r8, qword ptr [rbp - 0x230]
    r8 = v18716;

    // 0x142766e1d: or r11, rdi
    r11 = v20511;

    // 0x142766e30: mov rdi, r8
    rdi = v20478;

    // 0x142766e77: or r11, rax
    r11 = v20661;

    // 0x142766e8b: mov rax, rdi
    rax = v20701;

    // 0x142766e9f: or r11, rax
    r11 = v20705;

    // 0x142766ead: mov rcx, r15
    rcx = v19712;

    // 0x142766ef0: or r11, r8
    r11 = v20846;

    // 0x142766f46: or r11, rax
    r11 = v21008;

    // 0x142766f53: mov rdi, r11
    rdi = v21015;

    // 0x142766f56: xor rdi, rax
    rdi = v21022;

    // 0x142766f5d: mov rcx, rdi
    rcx = v21033;

    // 0x142766f64: mov rdx, rdi
    rdx = v21033;

    // 0x142766f6b: shr rdx, cl
    rdx = v21048;

    // 0x142766f7f: mov r8, r11
    r8 = v21015;

    // 0x142766f82: xor r8, rdi
    r8 = v21073;

    // 0x142766f89: mov rcx, r8
    rcx = v21084;

    // 0x142766f90: mov rax, r8
    rax = v21084;

    // 0x142766fa4: mov r9, rax
    r9 = v21120;

    // 0x142766fd6: mov rdi, r11
    rdi = v21015;

    // 0x142766fd9: xor rdi, rdx
    rdi = v21181;

    // 0x142766fe0: mov rcx, rdi
    rcx = v21192;

    // 0x142766fe7: mov r10, rdi
    r10 = v21192;

    // 0x142766ffb: mov rsi, r9
    rsi = v21131;

    // 0x142767020: mov r9, rax
    r9 = v21289;

    // 0x142767034: mov rdi, r11
    rdi = v21015;

    // 0x142767037: xor rdi, rdx
    rdi = v21304;

    // 0x14276703e: mov rcx, rdi
    rcx = v21315;

    // 0x142767045: mov rbx, rdi
    rbx = v21315;

    // 0x14276705f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v18145;

    // 0x14276708e: imul rdx, qword ptr [rbp - 0x120]
    rdx = v12471;

    // 0x1427670a8: sub rax, rdx
    rax = t375;

    // 0x1427670ab: imul rax, qword ptr [rbp - 0x140]
    rax = v21462;

    // 0x1427670c4: mov rax, qword ptr [rbp - 0x240]
    rax = v11827;

    // 0x1427670cb: mov r14, rax
    r14 = v21487;

    // 0x1427670d5: mov rcx, r14
    rcx = v21498;

    // 0x1427670dc: mov rbx, r14
    rbx = v21498;

    // 0x1427670f0: mov r15, rax
    r15 = v21487;

    // 0x1427670f3: mov r8, rax
    r8 = v21487;

    // 0x1427670fd: mov rcx, r15
    rcx = v21540;

    // 0x142767104: mov rax, r15
    rax = v21540;

    // 0x142767126: mov rdi, r8
    rdi = v21531;

    // 0x142767130: mov rcx, rdi
    rcx = v21602;

    // 0x142767137: mov r15, rdi
    r15 = v21602;

    // 0x142767155: mov r12, r8
    r12 = v21531;

    // 0x14276715f: mov rcx, r12
    rcx = v21660;

    // 0x142767166: mov r14, r12
    r14 = v21660;

    // 0x142767191: mov r15, r8
    r15 = v21531;

    // 0x14276719b: mov rcx, r15
    rcx = v21727;

    // 0x1427671a2: mov r12, r15
    r12 = v21727;

    // 0x1427671cd: mov rdi, qword ptr [rbp - 0x98]
    rdi = v11857;

    // 0x142767209: mov r8, rax
    r8 = v21869;

    // 0x14276721a: mov rax, qword ptr [rbp - 0x248]
    rax = v11840;

    // 0x142767221: mov rdi, rax
    rdi = v21891;

    // 0x14276722b: mov rcx, rdi
    rcx = v21902;

    // 0x142767232: mov rbx, rdi
    rbx = v21902;

    // 0x142767249: mov r15, rax
    r15 = v21891;

    // 0x142767253: mov rcx, r15
    rcx = v21949;

    // 0x14276725a: mov r12, r15
    r12 = v21949;

    // 0x1427672a8: mov rdi, rax
    rdi = v21891;

    // 0x1427672b2: mov rcx, rdi
    rcx = v22063;

    // 0x1427672b9: mov r15, rdi
    r15 = v22063;

    // 0x1427672fc: mov rdi, rax
    rdi = v21891;

    // 0x1427672ff: mov r8, rax
    r8 = v21891;

    // 0x142767309: mov rcx, rdi
    rcx = v22171;

    // 0x142767310: mov r15, rdi
    r15 = v22171;

    // 0x142767359: mov rdi, r8
    rdi = v22162;

    // 0x142767363: mov rcx, rdi
    rcx = v22286;

    // 0x14276736a: mov r8, rdi
    r8 = v22286;

    // 0x142767385: mov rcx, r8
    rcx = v22326;

    // 0x142767388: sub rcx, r14
    rcx = v22344;

    // 0x1427673b0: mov rax, qword ptr [rbp - 0xa0]
    rax = v11680;

    // 0x1427673b7: mov rdi, rax
    rdi = v22388;

    // 0x1427673ba: xor rdi, rdx
    rdi = t376;

    // 0x1427673bd: imul rdi, rdx
    rdi = t377;

    // 0x1427673c1: mov rcx, rdi
    rcx = v22399;

    // 0x1427673c4: shr rcx, 0x3c
    rcx = t378;

    // 0x1427673c8: mov r15, rdi
    r15 = v22399;

    // 0x1427673cb: shr r15, 0x20
    r15 = t379;

    // 0x1427673cf: shr r15, cl
    r15 = t380;

    // 0x1427673d2: add rbx, r14
    rbx = v21993;

    // 0x1427673d5: xor r15, rdi
    r15 = t381;

    // 0x1427673d8: imul r15, rdx
    r15 = t382;

    // 0x1427673dc: mov rdx, rax
    rdx = v22388;

    // 0x1427673df: mov rsi, rax
    rsi = v22388;

    // 0x1427673ec: xor rdx, rax
    rdx = t383;

    // 0x1427673ef: imul rdx, rax
    rdx = t384;

    // 0x1427673f3: mov rcx, rdx
    rcx = v22460;

    // 0x1427673f6: shr rcx, 0x3c
    rcx = t385;

    // 0x1427673fa: mov rdi, rdx
    rdi = v22460;

    // 0x1427673fd: shr rdi, 0x20
    rdi = t386;

    // 0x142767401: shr rdi, cl
    rdi = t387;

    // 0x142767404: xor rdi, rdx
    rdi = t388;

    // 0x142767407: imul rdi, rax
    rdi = t389;

    // 0x14276740b: xor rdi, r15
    rdi = t390;

    // 0x142767418: xor rdx, rdi
    rdx = t391;

    // 0x14276741b: mov rdi, rsi
    rdi = v22449;

    // 0x142767428: xor rdi, r12
    rdi = t392;

    // 0x14276742b: imul rdi, r12
    rdi = t393;

    // 0x14276742f: mov rcx, rdi
    rcx = v22527;

    // 0x142767432: shr rcx, 0x3c
    rcx = t394;

    // 0x142767436: mov r14, rdi
    r14 = v22527;

    // 0x142767439: shr r14, 0x20
    r14 = t395;

    // 0x14276743d: shr r14, cl
    r14 = t396;

    // 0x142767440: xor r14, rdi
    r14 = t397;

    // 0x142767443: imul r14, r12
    r14 = t398;

    // 0x142767447: xor r14, r15
    r14 = t399;

    // 0x14276744a: mov rdi, rsi
    rdi = v22449;

    // 0x142767457: xor rdi, r12
    rdi = t400;

    // 0x14276745a: imul rdi, r12
    rdi = t401;

    // 0x14276745e: mov rcx, rdi
    rcx = v22585;

    // 0x142767461: shr rcx, 0x3c
    rcx = t402;

    // 0x142767465: mov r13, rdi
    r13 = v22585;

    // 0x142767468: shr r13, 0x20
    r13 = t403;

    // 0x14276746c: shr r13, cl
    r13 = t404;

    // 0x142767479: xor rcx, r14
    rcx = t405;

    // 0x14276747c: or rcx, rdx
    rcx = t406;

    // 0x14276747f: xor r13, rdi
    r13 = t407;

    // 0x142767482: imul r13, r12
    r13 = t408;

    // 0x142767486: xor r13, r15
    r13 = t409;

    // 0x142767493: xor rdx, r13
    rdx = t410;

    // 0x142767496: mov r8, qword ptr [rbp - 0x98]
    r8 = v11857;

    // 0x1427674b7: sub r14, rbx
    r14 = v22679;

    // 0x1427674ba: imul r14, rax
    r14 = v22681;

    // 0x1427674c1: or rdx, rcx
    rdx = t411;

    // 0x1427674c4: sete r9b
    r9 = t412;

    // 0x1427674c8: mov rdi, rsi
    rdi = v22449;

    // 0x1427674d5: xor rdi, r12
    rdi = t413;

    // 0x1427674d8: imul rdi, r12
    rdi = t414;

    // 0x1427674dc: mov rcx, rdi
    rcx = v22720;

    // 0x1427674df: shr rcx, 0x3c
    rcx = t415;

    // 0x1427674e3: mov rdx, rdi
    rdx = v22720;

    // 0x1427674e6: shr rdx, 0x20
    rdx = t416;

    // 0x1427674ea: shr rdx, cl
    rdx = t417;

    // 0x1427674ed: xor rdx, rdi
    rdx = t418;

    // 0x1427674f0: imul rdx, r12
    rdx = t419;

    // 0x1427674f4: xor rdx, r15
    rdx = t420;

    // 0x1427674f7: lea r15, [rbx + r14]
    r15 = v22689;

    // 0x1427674fb: sub rdx, r15
    rdx = t421;

    // 0x142767508: mov r10, qword ptr [rbp - 0x100]
    r10 = v12353;

    // 0x14276750f: xor r10, rdi
    r10 = v22777;

    // 0x142767516: mov rcx, r10
    rcx = v22788;

    // 0x14276751d: mov rax, r10
    rax = v22788;

    // 0x142767531: add r12, rdx
    r12 = t422;

    // 0x142767542: mov r10, rax
    r10 = v22838;

    // 0x142767556: mov rax, qword ptr [rbp - 0x210]
    rax = v14473;

    // 0x14276755d: xor rax, r13
    rax = v22858;

    // 0x142767564: mov rcx, rax
    rcx = v22869;

    // 0x14276756b: mov rdx, rax
    rdx = v22869;

    // 0x142767572: shr rdx, cl
    rdx = v22884;

    // 0x142767582: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v17729;

    // 0x142767589: xor rsi, rax
    rsi = v22905;

    // 0x142767590: mov rcx, rsi
    rcx = v22916;

    // 0x142767597: mov rdi, rsi
    rdi = v22916;

    // 0x1427675b2: xor r11, rax
    r11 = v22956;

    // 0x1427675b9: mov rcx, r11
    rcx = v22965;

    // 0x1427675c0: mov rsi, r11
    rsi = v22965;

    // 0x142767605: mov rdi, rsi
    rdi = v23063;

    // 0x14276760e: and r9d, esi
    r9 = t423;

    // 0x142767618: imul r12, r9
    r12 = t424;

    // 0x14276761f: sub r10, r12
    r10 = t425;

    // 0x14276762c: add rax, r10
    rax = t426;

    // 0x142767636: mov rdx, qword ptr [rbp - 0x90]
    rdx = v12761;

    // 0x142767662: add rax, rdi
    rax = t427;

    // 0x142767672: imul rax, rdx
    rax = v23192;

    // 0x142767676: add r14, r12
    r14 = t428;

    // 0x142767679: lea rdi, [r14 + rbx]
    rdi = v23229;

    // 0x14276767d: add rdi, rax
    rdi = t429;

    // 0x14276768a: mov r13, qword ptr [rbp - 0x80]
    r13 = v11775;

    // 0x14276768e: mov r11, r13
    r11 = v23249;

    // 0x142767691: xor r11, r9
    r11 = t430;

    // 0x142767694: imul r11, r9
    r11 = t431;

    // 0x142767698: mov rcx, r11
    rcx = v23260;

    // 0x14276769b: shr rcx, 0x3c
    rcx = t432;

    // 0x14276769f: mov rsi, r11
    rsi = v23260;

    // 0x1427676a2: shr rsi, 0x20
    rsi = t433;

    // 0x1427676a6: shr rsi, cl
    rsi = t434;

    // 0x1427676b3: sub rdx, rdi
    rdx = t435;

    // 0x1427676b6: xor rsi, r11
    rsi = t436;

    // 0x1427676b9: imul rsi, r9
    rsi = t437;

    // 0x1427676c7: mov rdi, r13
    rdi = v23249;

    // 0x1427676ca: xor rdi, r11
    rdi = t438;

    // 0x1427676cd: imul rdi, r11
    rdi = t439;

    // 0x1427676d1: mov rcx, rdi
    rcx = v23321;

    // 0x1427676d4: shr rcx, 0x3c
    rcx = t440;

    // 0x1427676d8: mov r9, rdi
    r9 = v23321;

    // 0x1427676db: shr r9, 0x20
    r9 = t441;

    // 0x1427676df: shr r9, cl
    r9 = t442;

    // 0x1427676e2: xor r9, rdi
    r9 = t443;

    // 0x1427676f9: imul rdx, rcx
    rdx = v23291;

    // 0x1427676fd: imul r9, r11
    r9 = t444;

    // 0x142767701: xor r9, rsi
    r9 = t445;

    // 0x142767713: sete dil
    rdi = t446;

    // 0x142767717: mov r8d, edi
    r8 = t447;

    // 0x142767727: mov r9, r13
    r9 = v23249;

    // 0x14276772a: xor r9, rdi
    r9 = t448;

    // 0x14276772d: imul r9, rdi
    r9 = t449;

    // 0x142767731: mov rcx, r9
    rcx = v23436;

    // 0x142767734: shr rcx, 0x3c
    rcx = t450;

    // 0x142767738: mov r11, r9
    r11 = v23436;

    // 0x14276773b: shr r11, 0x20
    r11 = t451;

    // 0x14276773f: shr r11, cl
    r11 = t452;

    // 0x142767742: xor r11, r9
    r11 = t453;

    // 0x142767745: imul r11, rdi
    r11 = t454;

    // 0x142767749: mov edi, r8d
    rdi = t447;

    // 0x14276774c: and edi, r10d
    rdi = t455;

    // 0x14276774f: xor r11, rsi
    r11 = t456;

    // 0x142767762: sete r8b
    r8 = t457;

    // 0x142767777: mov r10, r13
    r10 = v23249;

    // 0x14276777a: mov r11, r13
    r11 = v23249;

    // 0x14276777d: xor r11, r9
    r11 = t458;

    // 0x142767780: imul r11, r9
    r11 = t459;

    // 0x142767784: mov rcx, r11
    rcx = v23532;

    // 0x142767787: shr rcx, 0x3c
    rcx = t460;

    // 0x14276778b: mov r13, r11
    r13 = v23532;

    // 0x14276778e: shr r13, 0x20
    r13 = t461;

    // 0x142767792: shr r13, cl
    r13 = t462;

    // 0x142767795: xor r13, r11
    r13 = t463;

    // 0x142767798: imul r13, r9
    r13 = t464;

    // 0x14276779c: xor r13, rsi
    r13 = t465;

    // 0x1427677af: sete r9b
    r9 = t466;

    // 0x1427677b3: mov r13d, r9d
    r13 = t467;

    // 0x1427677c7: mov r11, r10
    r11 = v23521;

    // 0x1427677ca: xor r11, r9
    r11 = t468;

    // 0x1427677cd: imul r11, r9
    r11 = t469;

    // 0x1427677d1: mov rcx, r11
    rcx = v23619;

    // 0x1427677d4: shr rcx, 0x3c
    rcx = t470;

    // 0x1427677d8: mov r10, r11
    r10 = v23619;

    // 0x1427677db: shr r10, 0x20
    r10 = t471;

    // 0x1427677df: shr r10, cl
    r10 = t472;

    // 0x1427677e2: mov ecx, r8d
    rcx = t473;

    // 0x1427677e5: and ecx, r13d
    rcx = t474;

    // 0x1427677e8: and ecx, edi
    rcx = t475;

    // 0x1427677ea: mov r8, rcx
    r8 = v23660;

    // 0x1427677ed: xor r10, r11
    r10 = t476;

    // 0x1427677f0: imul r10, r9
    r10 = t477;

    // 0x1427677f4: xor r10, rsi
    r10 = t478;

    // 0x1427677fe: mov rcx, r10
    rcx = v23680;

    // 0x142767801: sub rcx, r15
    rcx = t479;

    // 0x142767804: sub rcx, r12
    rcx = t480;

    // 0x142767807: sub rcx, rax
    rcx = t481;

    // 0x14276780a: sub rcx, rdx
    rcx = t482;

    // 0x142767817: add rsi, rcx
    rsi = t483;

    // 0x14276781a: add rbx, qword ptr [rbp - 0x268]
    rbx = v11527;

    // 0x142767821: add rbx, r14
    rbx = t484;

    // 0x142767824: add rbx, rax
    rbx = t485;

    // 0x142767827: add rbx, rdx
    rbx = t486;

    // 0x142767834: add rax, rbx
    rax = t487;

    // 0x142767837: mov r10, rax
    r10 = v23776;

    // 0x14276783a: mov eax, dword ptr [rbp - 0xa0]
    rax = t488;

    // 0x142767840: imul rsi, r8
    rsi = t489;

    // 0x14276784e: mov r9, rax
    r9 = v23787;

    // 0x142767851: xor r9, rdx
    r9 = t490;

    // 0x142767854: imul r9, rdx
    r9 = t491;

    // 0x142767858: mov rcx, r9
    rcx = v23804;

    // 0x14276785b: shr rcx, 0x3c
    rcx = t492;

    // 0x14276785f: mov rdi, r9
    rdi = v23804;

    // 0x142767862: shr rdi, 0x20
    rdi = t493;

    // 0x142767866: shr rdi, cl
    rdi = t494;

    // 0x142767869: add r10, rsi
    r10 = t495;

    // 0x142767873: xor rdi, r9
    rdi = t496;

    // 0x142767876: imul rdi, rdx
    rdi = t497;

    // 0x142767884: mov r9, rax
    r9 = v23787;

    // 0x142767887: xor r9, rsi
    r9 = t498;

    // 0x14276788a: imul r9, rsi
    r9 = t499;

    // 0x14276788e: mov rcx, r9
    rcx = v23874;

    // 0x142767891: shr rcx, 0x3c
    rcx = t500;

    // 0x142767895: mov rdx, r9
    rdx = v23874;

    // 0x142767898: shr rdx, 0x20
    rdx = t501;

    // 0x14276789c: shr rdx, cl
    rdx = t502;

    // 0x14276789f: xor rdx, r9
    rdx = t503;

    // 0x1427678a2: imul rdx, rsi
    rdx = t504;

    // 0x1427678a6: xor rdi, rdx
    rdi = t505;

    // 0x1427678b3: xor rsi, rdi
    rsi = t506;

    // 0x1427678c0: mov r9, rax
    r9 = v23787;

    // 0x1427678c3: xor r9, rdi
    r9 = t507;

    // 0x1427678c6: imul r9, rdi
    r9 = t508;

    // 0x1427678ca: mov rcx, r9
    rcx = v23941;

    // 0x1427678cd: shr rcx, 0x3c
    rcx = t509;

    // 0x1427678d1: mov r11, r9
    r11 = v23941;

    // 0x1427678d4: shr r11, 0x20
    r11 = t510;

    // 0x1427678d8: shr r11, cl
    r11 = t511;

    // 0x1427678db: xor r11, r9
    r11 = t512;

    // 0x1427678de: imul r11, rdi
    r11 = t513;

    // 0x1427678e2: xor r11, rdx
    r11 = t514;

    // 0x1427678e5: movabs rdi, 0x5003120c69f23d81
    rdi = 0x5003120c69f23d81;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t515;
    *(uint8_t*)0x7fff001fee4e = t516;
    *(uint8_t*)0x7fff001fee4d = t517;
    *(uint8_t*)0x7fff001fee4c = t518;
    *(uint8_t*)0x7fff001fee4b = t519;
    *(uint8_t*)0x7fff001fee4a = t520;
    *(uint8_t*)0x7fff001fee49 = t521;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t522;
    *(uint8_t*)0x7fff001fee76 = t523;
    *(uint8_t*)0x7fff001fee75 = t524;
    *(uint8_t*)0x7fff001fee74 = t525;
    *(uint8_t*)0x7fff001fee73 = t526;
    *(uint8_t*)0x7fff001fee72 = t527;
    *(uint8_t*)0x7fff001fee71 = t528;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t529;
    *(uint8_t*)0x7fff001fee96 = t530;
    *(uint8_t*)0x7fff001fee95 = t531;
    *(uint8_t*)0x7fff001fee94 = t532;
    *(uint8_t*)0x7fff001fee93 = t533;
    *(uint8_t*)0x7fff001fee92 = t534;
    *(uint8_t*)0x7fff001fee91 = t535;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t536;
    *(uint8_t*)0x7fff001feece = t537;
    *(uint8_t*)0x7fff001feecd = t538;
    *(uint8_t*)0x7fff001feecc = t539;
    *(uint8_t*)0x7fff001feecb = t540;
    *(uint8_t*)0x7fff001feeca = t541;
    *(uint8_t*)0x7fff001feec9 = t542;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t543;
    *(uint8_t*)0x7fff001fee26 = t544;
    *(uint8_t*)0x7fff001fee25 = t545;
    *(uint8_t*)0x7fff001fee24 = t546;
    *(uint8_t*)0x7fff001fee23 = t547;
    *(uint8_t*)0x7fff001fee22 = t548;
    *(uint8_t*)0x7fff001fee21 = t549;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t550;
    *(uint8_t*)0x7fff001fef2e = t551;
    *(uint8_t*)0x7fff001fef2d = t552;
    *(uint8_t*)0x7fff001fef2c = t553;
    *(uint8_t*)0x7fff001fef2b = t554;
    *(uint8_t*)0x7fff001fef2a = t555;
    *(uint8_t*)0x7fff001fef29 = t556;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t557;
    *(uint8_t*)0x7fff001fef3e = t558;
    *(uint8_t*)0x7fff001fef3d = t559;
    *(uint8_t*)0x7fff001fef3c = t560;
    *(uint8_t*)0x7fff001fef3b = t561;
    *(uint8_t*)0x7fff001fef3a = t562;
    *(uint8_t*)0x7fff001fef39 = t563;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t564;
    *(uint8_t*)0x7fff001fef46 = t565;
    *(uint8_t*)0x7fff001fef45 = t566;
    *(uint8_t*)0x7fff001fef44 = t567;
    *(uint8_t*)0x7fff001fef43 = t568;
    *(uint8_t*)0x7fff001fef42 = t569;
    *(uint8_t*)0x7fff001fef41 = t570;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t571;
    *(uint8_t*)0x7fff001fef66 = t572;
    *(uint8_t*)0x7fff001fef65 = t573;
    *(uint8_t*)0x7fff001fef64 = t574;
    *(uint8_t*)0x7fff001fef63 = t575;
    *(uint8_t*)0x7fff001fef62 = t576;
    *(uint8_t*)0x7fff001fef61 = t577;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t578;
    *(uint8_t*)0x7fff001fef96 = t579;
    *(uint8_t*)0x7fff001fef95 = t580;
    *(uint8_t*)0x7fff001fef94 = t581;
    *(uint8_t*)0x7fff001fef93 = t582;
    *(uint8_t*)0x7fff001fef92 = t583;
    *(uint8_t*)0x7fff001fef91 = t584;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t585;
    *(uint8_t*)0x7fff001fef9e = t586;
    *(uint8_t*)0x7fff001fef9d = t587;
    *(uint8_t*)0x7fff001fef9c = t588;
    *(uint8_t*)0x7fff001fef9b = t589;
    *(uint8_t*)0x7fff001fef9a = t590;
    *(uint8_t*)0x7fff001fef99 = t591;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t592;
    *(uint8_t*)0x7fff001fefb6 = t593;
    *(uint8_t*)0x7fff001fefb5 = t594;
    *(uint8_t*)0x7fff001fefb4 = t595;
    *(uint8_t*)0x7fff001fefb3 = t596;
    *(uint8_t*)0x7fff001fefb2 = t597;
    *(uint8_t*)0x7fff001fefb1 = t598;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140487f86: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b4a05c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b4a06d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141050070: push rbp
    *(uint8_t*)0x7fff001fee37 = t571;
    *(uint8_t*)0x7fff001fee36 = t572;
    *(uint8_t*)0x7fff001fee35 = t573;
    *(uint8_t*)0x7fff001fee34 = t574;
    *(uint8_t*)0x7fff001fee33 = t575;
    *(uint8_t*)0x7fff001fee32 = t576;
    *(uint8_t*)0x7fff001fee31 = t577;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14105007f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x141050088: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t599;
    *(uint8_t*)0x7fff001fed8e = t600;
    *(uint8_t*)0x7fff001fed8d = t601;
    *(uint8_t*)0x7fff001fed8c = t602;
    *(uint8_t*)0x7fff001fed8b = t603;
    *(uint8_t*)0x7fff001fed8a = t604;
    *(uint8_t*)0x7fff001fed89 = t605;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x141050097: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t606;
    *(uint8_t*)0x7fff001fedee = t607;
    *(uint8_t*)0x7fff001feded = t608;
    *(uint8_t*)0x7fff001fedec = t609;
    *(uint8_t*)0x7fff001fedeb = t610;
    *(uint8_t*)0x7fff001fedea = t611;
    *(uint8_t*)0x7fff001fede9 = t612;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x1410500ab: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v2833;

    // 0x1410500d8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc365ce653856ea4e;

    // 0x14105013b: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2963;

    // 0x141050160: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3005;

    // 0x141050170: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xfc1fb0a0c716ca0d;

    // 0x141050177: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3037;

    // 0x14105018a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xfc1fb0a0c716ca0e;

    // 0x141050194: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3067;

    // 0x1410502db: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3233;

    // 0x1410502ed: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x14105032c: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2869;

    // 0x141050338: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3541;

    // 0x141050389: movups xmmword ptr [rax + r12], xmm0
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x14105038e: mov qword ptr [r9 + rsi], r8
    *(uint64_t*)0x7fff001fed70 = v3206;

    // 0x1410503a8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1233bd08f85d5fb;

    // 0x1410503bf: cmp r15, rax
    *(bytes<0>*)<sym> = 0x27dbe555ef386d79;

    // 0x1410503d2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x27dbe555ef386d7a;

    // 0x141050483: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2850;

    // 0x1410504ac: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3997;

    // 0x1410504b3: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v4016;

    // 0x141050508: cmp r10, rcx
    *(bytes<0>*)<sym> = t613;

    // 0x141050536: movzx eax, al
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x141050539: and edi, eax
    *(bytes<0>*)<sym> = t616;

    // 0x14105053b: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t617;
    *(uint8_t*)0x7fff001fedae = t618;
    *(uint8_t*)0x7fff001fedad = t619;
    *(uint8_t*)0x7fff001fedac = t620;
    *(uint8_t*)0x7fff001fedab = t621;
    *(uint8_t*)0x7fff001fedaa = t622;
    *(uint8_t*)0x7fff001feda9 = t623;
    *(uint64_t*)0x7fff001feda8 = v4187;

    // 0x14105060e: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t624;
    *(uint8_t*)0x7fff001fedc6 = t625;
    *(uint8_t*)0x7fff001fedc5 = t626;
    *(uint8_t*)0x7fff001fedc4 = t627;
    *(uint8_t*)0x7fff001fedc3 = t628;
    *(uint8_t*)0x7fff001fedc2 = t629;
    *(uint8_t*)0x7fff001fedc1 = t630;
    *(uint64_t*)0x7fff001fedc0 = v4438;

    // 0x14105062e: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4482;

    // 0x141050639: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4499;

    // 0x141050671: mov word ptr [rcx + r10], r13w
    *(uint16_t*)0x7fff001fed70 = 0x100;

    // 0x141050690: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4595;

    // 0x1410506a5: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4619;

    // 0x1410506dc: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v4495;

    // 0x1410506f8: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4732;

    // 0x1410507c3: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4963;

    // 0x14105080c: cmp r15, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x141050881: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v5070;

    // 0x14105091b: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v5232;

    // 0x14105091f: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t639;
    *(uint8_t*)0x7fff001fee4e = t640;
    *(uint8_t*)0x7fff001fee4d = t641;
    *(uint8_t*)0x7fff001fee4c = t642;
    *(uint8_t*)0x7fff001fee4b = t643;
    *(uint8_t*)0x7fff001fee4a = t644;
    *(uint8_t*)0x7fff001fee49 = t645;
    *(uint64_t*)0x7fff001fee48 = v5330;

    // 0x141050931: and esi, edx
    *(bytes<0>*)<sym> = t646;

    // 0x141050956: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v5451;

    // 0x1410509ae: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5543;

    // 0x1410509c0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5562;

    // 0x1410509d2: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xba;
    *(uint8_t*)0x7fff001fefee = 0x26;
    *(uint8_t*)0x7fff001fefed = 0x52;
    *(uint8_t*)0x7fff001fefec = 0xc8;
    *(uint64_t*)0x7fff001fefe8 = v5575;

    // 0x1410509fb: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v5612;

    // 0x140c7fc28: push rbp
    *(uint8_t*)0x7fff001fee37 = t647;
    *(uint8_t*)0x7fff001fee36 = t648;
    *(uint8_t*)0x7fff001fee35 = t649;
    *(uint8_t*)0x7fff001fee34 = t650;
    *(uint8_t*)0x7fff001fee33 = t651;
    *(uint8_t*)0x7fff001fee32 = t652;
    *(uint8_t*)0x7fff001fee31 = t653;
    *(uint64_t*)0x7fff001fee30 = v5819;

    // 0x140c7fc37: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t654;
    *(uint8_t*)0x7fff001fedf6 = t655;
    *(uint8_t*)0x7fff001fedf5 = t656;
    *(uint8_t*)0x7fff001fedf4 = t657;
    *(uint8_t*)0x7fff001fedf3 = t658;
    *(uint8_t*)0x7fff001fedf2 = t659;
    *(uint8_t*)0x7fff001fedf1 = t660;
    *(uint64_t*)0x7fff001fedf0 = v5846;

    // 0x140c7fc40: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t661;
    *(uint8_t*)0x7fff001fed86 = t662;
    *(uint8_t*)0x7fff001fed85 = t663;
    *(uint8_t*)0x7fff001fed84 = t664;
    *(uint8_t*)0x7fff001fed83 = t665;
    *(uint8_t*)0x7fff001fed82 = t666;
    *(uint8_t*)0x7fff001fed81 = t667;
    *(uint64_t*)0x7fff001fed80 = v5859;

    // 0x140c7fc4c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t668;
    *(uint8_t*)0x7fff001fedbe = t669;
    *(uint8_t*)0x7fff001fedbd = t670;
    *(uint8_t*)0x7fff001fedbc = t671;
    *(uint8_t*)0x7fff001fedbb = t672;
    *(uint8_t*)0x7fff001fedba = t673;
    *(uint8_t*)0x7fff001fedb9 = t674;
    *(uint64_t*)0x7fff001fedb8 = v5872;

    // 0x140c7fc79: cmp r15, rax
    *(bytes<0>*)<sym> = 0x73ead0747938b249;

    // 0x140c7fc7f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5915;

    // 0x140c7fc8f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x73ead0747938b24a;

    // 0x140c7fcba: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5979;

    // 0x140c7fce1: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t675;
    *(uint8_t*)0x7fff001fedae = t676;
    *(uint8_t*)0x7fff001fedad = t677;
    *(uint8_t*)0x7fff001fedac = t678;
    *(uint8_t*)0x7fff001fedab = t679;
    *(uint8_t*)0x7fff001fedaa = t680;
    *(uint8_t*)0x7fff001feda9 = t681;
    *(uint64_t*)0x7fff001feda8 = v6016;

    // 0x140c7fcf0: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6029;

    // 0x140c7fcfc: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t682;
    *(uint8_t*)0x7fff001fed2e = t683;
    *(uint8_t*)0x7fff001fed2d = t684;
    *(uint8_t*)0x7fff001fed2c = t685;
    *(uint8_t*)0x7fff001fed2b = t686;
    *(uint8_t*)0x7fff001fed2a = t687;
    *(uint8_t*)0x7fff001fed29 = t688;
    *(uint64_t*)0x7fff001fed28 = v6042;

    // 0x140c7fd0b: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v6055;

    // 0x140c7fd1a: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t689;
    *(uint8_t*)0x7fff001fed1e = t690;
    *(uint8_t*)0x7fff001fed1d = t691;
    *(uint8_t*)0x7fff001fed1c = t692;
    *(uint8_t*)0x7fff001fed1b = t693;
    *(uint8_t*)0x7fff001fed1a = t694;
    *(uint8_t*)0x7fff001fed19 = t695;
    *(uint64_t*)0x7fff001fed18 = v6068;

    // 0x140c7fd29: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t696;
    *(uint8_t*)0x7fff001fed16 = t697;
    *(uint8_t*)0x7fff001fed15 = t698;
    *(uint8_t*)0x7fff001fed14 = t699;
    *(uint8_t*)0x7fff001fed13 = t700;
    *(uint8_t*)0x7fff001fed12 = t701;
    *(uint8_t*)0x7fff001fed11 = t702;
    *(uint64_t*)0x7fff001fed10 = v6081;

    // 0x140c7fd40: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t703;
    *(uint8_t*)0x7fff001fee26 = t704;
    *(uint8_t*)0x7fff001fee25 = t705;
    *(uint8_t*)0x7fff001fee24 = t706;
    *(uint8_t*)0x7fff001fee23 = t707;
    *(uint8_t*)0x7fff001fee22 = t708;
    *(uint8_t*)0x7fff001fee21 = t709;
    *(uint64_t*)0x7fff001fee20 = v6096;

    // 0x140c7fd54: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t710;
    *(uint8_t*)0x7fff001fed06 = t711;
    *(uint8_t*)0x7fff001fed05 = t712;
    *(uint8_t*)0x7fff001fed04 = t713;
    *(uint8_t*)0x7fff001fed03 = t714;
    *(uint8_t*)0x7fff001fed02 = t715;
    *(uint8_t*)0x7fff001fed01 = t716;
    *(uint64_t*)0x7fff001fed00 = v6111;

    // 0x140c7fd63: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v6124;

    // 0x140c7fd72: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v6137;

    // 0x140c7fd81: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v6150;

    // 0x140c7fd8f: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001fecf7 = t696;
    *(uint8_t*)0x7fff001fecf6 = t697;
    *(uint8_t*)0x7fff001fecf5 = t698;
    *(uint8_t*)0x7fff001fecf4 = t699;
    *(uint8_t*)0x7fff001fecf3 = t700;
    *(uint8_t*)0x7fff001fecf2 = t701;
    *(uint8_t*)0x7fff001fecf1 = t702;
    *(uint64_t*)0x7fff001fecf0 = v6081;

    // 0x140c7fdc7: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fecf7 = t717;
    *(uint8_t*)0x7fff001fecf6 = t718;
    *(uint8_t*)0x7fff001fecf5 = t719;
    *(uint8_t*)0x7fff001fecf4 = t720;
    *(uint8_t*)0x7fff001fecf3 = t721;
    *(uint8_t*)0x7fff001fecf2 = t722;
    *(uint8_t*)0x7fff001fecf1 = t723;
    *(uint64_t*)0x7fff001fecf0 = v6012;

    // 0x140c7fdff: mov qword ptr [r9 + r8], r13
    *(uint8_t*)0x7fff001fecf7 = t689;
    *(uint8_t*)0x7fff001fecf6 = t690;
    *(uint8_t*)0x7fff001fecf5 = t691;
    *(uint8_t*)0x7fff001fecf4 = t692;
    *(uint8_t*)0x7fff001fecf3 = t693;
    *(uint8_t*)0x7fff001fecf2 = t694;
    *(uint8_t*)0x7fff001fecf1 = t695;
    *(uint64_t*)0x7fff001fecf0 = v6068;

    // 0x140c7fe37: mov qword ptr [r9 + r8], rax
    *(uint64_t*)0x7fff001fecf0 = v5979;

    // 0x140c7fe6f: mov qword ptr [r9 + r8], rsi
    *(uint8_t*)0x7fff001fecf7 = t675;
    *(uint8_t*)0x7fff001fecf6 = t676;
    *(uint8_t*)0x7fff001fecf5 = t677;
    *(uint8_t*)0x7fff001fecf4 = t678;
    *(uint8_t*)0x7fff001fecf3 = t679;
    *(uint8_t*)0x7fff001fecf2 = t680;
    *(uint8_t*)0x7fff001fecf1 = t681;
    *(uint64_t*)0x7fff001fecf0 = v6016;

    // 0x140c7fea7: mov qword ptr [r9 + r8], rdi
    *(uint8_t*)0x7fff001fecf7 = t724;
    *(uint8_t*)0x7fff001fecf6 = t725;
    *(uint8_t*)0x7fff001fecf5 = t726;
    *(uint8_t*)0x7fff001fecf4 = t727;
    *(uint8_t*)0x7fff001fecf3 = t728;
    *(uint8_t*)0x7fff001fecf2 = t729;
    *(uint8_t*)0x7fff001fecf1 = t730;
    *(uint64_t*)0x7fff001fecf0 = v6109;

    // 0x140c7fedf: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fecf7 = t731;
    *(uint8_t*)0x7fff001fecf6 = t732;
    *(uint8_t*)0x7fff001fecf5 = t733;
    *(uint8_t*)0x7fff001fecf4 = t734;
    *(uint8_t*)0x7fff001fecf3 = t735;
    *(uint8_t*)0x7fff001fecf2 = t736;
    *(uint8_t*)0x7fff001fecf1 = t737;
    *(uint64_t*)0x7fff001fecf0 = v6094;

    // 0x140c7ff1b: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fecf7 = t738;
    *(uint8_t*)0x7fff001fecf6 = t739;
    *(uint8_t*)0x7fff001fecf5 = t740;
    *(uint8_t*)0x7fff001fecf4 = t741;
    *(uint8_t*)0x7fff001fecf3 = t742;
    *(uint8_t*)0x7fff001fecf2 = t743;
    *(uint8_t*)0x7fff001fecf1 = t744;
    *(uint64_t*)0x7fff001fecf0 = v6599;

    // 0x140c7ff56: movups xmmword ptr [rsi + rdx], xmm0
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x140c7ffe3: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v6796;

    // 0x140c7ffed: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v6815;

    // 0x140c7fffe: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6645;

    // 0x140c8000f: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x75;
    *(uint8_t*)0x7fff001fed9e = 0x38;
    *(uint8_t*)0x7fff001fed9d = 0xca;
    *(uint8_t*)0x7fff001fed9c = 0x21;
    *(uint64_t*)0x7fff001fed98 = v6861;

    // 0x140c80019: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v6880;

    // 0x140c80020: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v5885;

    // 0x140c80034: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xe455dd4401a7bdc6;

    // 0x140c8003b: mov qword ptr [rsi + r9], rdx
    *(uint64_t*)0x7fff001fecf0 = v6695;

    // 0x140c8004b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x46685bac27749484;

    // 0x140c8005f: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x46685bac27749483;

    // 0x140c8006b: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v6927;

    // 0x140c80076: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6997;

    // 0x140c800ca: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6959;

    // 0x140c8014c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7251;

    // 0x140c8021c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7485;

    // 0x140c8026b: mov qword ptr [rcx + r14], rdi
    *(uint64_t*)0x7fff001fecf0 = v7579;

    // 0x140c80285: cmp r13, rax
    *(bytes<0>*)<sym> = t745;

    // 0x140c802b3: and edi, r11d
    *(bytes<0>*)<sym> = t746;

    // 0x140c802b6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t747;
    *(uint8_t*)0x7fff001fedce = t748;
    *(uint8_t*)0x7fff001fedcd = t749;
    *(uint8_t*)0x7fff001fedcc = t750;
    *(uint8_t*)0x7fff001fedcb = t751;
    *(uint8_t*)0x7fff001fedca = t752;
    *(uint8_t*)0x7fff001fedc9 = t753;
    *(uint64_t*)0x7fff001fedc8 = v7672;

    // 0x140c8039d: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v7938;

    // 0x140c803bf: mov byte ptr [rdx + rcx], sil
    *(uint8_t*)0x7fff001ff080 = 0x0;

    // 0x140c803fd: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x18;
    *(uint8_t*)0x7fff001ff009 = 0x48;
    *(uint64_t*)0x7fff001ff008 = v8038;

    // 0x140c80401: and r8d, r11d
    *(bytes<0>*)<sym> = t754;

    // 0x140c80404: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t755;
    *(uint8_t*)0x7fff001fed66 = t756;
    *(uint8_t*)0x7fff001fed65 = t757;
    *(uint8_t*)0x7fff001fed64 = t758;
    *(uint8_t*)0x7fff001fed63 = t759;
    *(uint8_t*)0x7fff001fed62 = t760;
    *(uint8_t*)0x7fff001fed61 = t761;
    *(uint64_t*)0x7fff001fed60 = v8052;

    // 0x140c80415: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t762;
    *(uint8_t*)0x7fff001fed4e = t763;
    *(uint8_t*)0x7fff001fed4d = t764;
    *(uint8_t*)0x7fff001fed4c = t765;
    *(uint8_t*)0x7fff001fed4b = t766;
    *(uint8_t*)0x7fff001fed4a = t767;
    *(uint8_t*)0x7fff001fed49 = t768;
    *(uint64_t*)0x7fff001fed48 = v8081;

    // 0x140c804de: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v8298;

    // 0x140c804fc: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v8200;

    // 0x140c8052b: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v8389;

    // 0x140c8053c: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v5383;

    // 0x140c80559: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd3 = 0x8;
    *(uint8_t*)0x7fff001fedd2 = 0x4f;
    *(uint8_t*)0x7fff001fedd1 = 0xbb;
    *(uint64_t*)0x7fff001fedd0 = v7934;

    // 0x140c80570: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8481;

    // 0x140c8058e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8518;

    // 0x140c806e4: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v8918;

    // 0x140c8075f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t769;
    *(uint8_t*)0x7fff001fed5e = t770;
    *(uint8_t*)0x7fff001fed5d = t771;
    *(uint8_t*)0x7fff001fed5c = t772;
    *(uint8_t*)0x7fff001fed5b = t773;
    *(uint8_t*)0x7fff001fed5a = t774;
    *(uint8_t*)0x7fff001fed59 = t775;
    *(uint64_t*)0x7fff001fed58 = v9088;

    // 0x140c807d9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9224;

    // 0x140c807fa: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v9086;

    // 0x140c80844: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t776;
    *(uint8_t*)0x7fff001fee46 = t777;
    *(uint8_t*)0x7fff001fee45 = t778;
    *(uint8_t*)0x7fff001fee44 = t779;
    *(uint8_t*)0x7fff001fee43 = t780;
    *(uint8_t*)0x7fff001fee42 = t781;
    *(uint8_t*)0x7fff001fee41 = t782;
    *(uint64_t*)0x7fff001fee40 = v9096;

    // 0x140c80848: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t783;
    *(uint8_t*)0x7fff001fee4e = t784;
    *(uint8_t*)0x7fff001fee4d = t785;
    *(uint8_t*)0x7fff001fee4c = t786;
    *(uint8_t*)0x7fff001fee4b = t787;
    *(uint8_t*)0x7fff001fee4a = t788;
    *(uint8_t*)0x7fff001fee49 = t789;
    *(uint64_t*)0x7fff001fee48 = v9324;

    // 0x140c8085b: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v9289;

    // 0x140c80869: mov qword ptr [r12 + 0x30], rdx
    *(uint64_t*)0x7fff001fee70 = v9442;

    // 0x140c808d3: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t790;
    *(uint8_t*)0x7fff001fee8e = t791;
    *(uint8_t*)0x7fff001fee8d = t792;
    *(uint8_t*)0x7fff001fee8c = t793;
    *(uint8_t*)0x7fff001fee8b = t794;
    *(uint8_t*)0x7fff001fee8a = t795;
    *(uint8_t*)0x7fff001fee89 = t796;
    *(uint64_t*)0x7fff001fee88 = v9550;

    // 0x140c80902: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t797;
    *(uint8_t*)0x7fff001fedee = t798;
    *(uint8_t*)0x7fff001feded = t799;
    *(uint8_t*)0x7fff001fedec = t800;
    *(uint8_t*)0x7fff001fedeb = t759;
    *(uint8_t*)0x7fff001fedea = t760;
    *(uint8_t*)0x7fff001fede9 = t761;
    *(uint64_t*)0x7fff001fede8 = v9600;

    // 0x140c8094e: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t801;
    *(uint8_t*)0x7fff001feece = t802;
    *(uint8_t*)0x7fff001feecd = t803;
    *(uint8_t*)0x7fff001feecc = t804;
    *(uint8_t*)0x7fff001feecb = t805;
    *(uint8_t*)0x7fff001feeca = t806;
    *(uint8_t*)0x7fff001feec9 = t807;
    *(uint64_t*)0x7fff001feec8 = v9702;

    // 0x140c8098e: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fef28 = v9766;

    // 0x140c809be: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9816;

    // 0x140c80aac: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t808;
    *(uint8_t*)0x7fff001fef36 = t809;
    *(uint8_t*)0x7fff001fef35 = t810;
    *(uint8_t*)0x7fff001fef34 = t811;
    *(uint8_t*)0x7fff001fef33 = t812;
    *(uint8_t*)0x7fff001fef32 = t813;
    *(uint8_t*)0x7fff001fef31 = t814;
    *(uint64_t*)0x7fff001fef30 = v10104;

    // 0x140c80ace: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t815;
    *(uint8_t*)0x7fff001fef3e = t816;
    *(uint8_t*)0x7fff001fef3d = t817;
    *(uint8_t*)0x7fff001fef3c = t818;
    *(uint8_t*)0x7fff001fef3b = t819;
    *(uint8_t*)0x7fff001fef3a = t820;
    *(uint8_t*)0x7fff001fef39 = t821;
    *(uint64_t*)0x7fff001fef38 = v10146;

    // 0x140c80b21: mov qword ptr [r10 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t822;
    *(uint8_t*)0x7fff001fef46 = t823;
    *(uint8_t*)0x7fff001fef45 = t824;
    *(uint8_t*)0x7fff001fef44 = t825;
    *(uint8_t*)0x7fff001fef43 = t826;
    *(uint8_t*)0x7fff001fef42 = t827;
    *(uint8_t*)0x7fff001fef41 = t828;
    *(uint64_t*)0x7fff001fef40 = v10230;

    // 0x140c80bad: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t829;
    *(uint8_t*)0x7fff001fefb6 = t830;
    *(uint8_t*)0x7fff001fefb5 = t831;
    *(uint8_t*)0x7fff001fefb4 = t832;
    *(uint8_t*)0x7fff001fefb3 = t833;
    *(uint8_t*)0x7fff001fefb2 = t834;
    *(uint8_t*)0x7fff001fefb1 = t835;
    *(uint64_t*)0x7fff001fefb0 = v10390;

    // 0x140c80be0: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t836;
    *(uint8_t*)0x7fff001fefde = t837;
    *(uint8_t*)0x7fff001fefdd = t838;
    *(uint8_t*)0x7fff001fefdb = t839;
    *(uint8_t*)0x7fff001fefda = t840;
    *(uint8_t*)0x7fff001fefd9 = t841;
    *(uint64_t*)0x7fff001fefd8 = v10445;

    // 0x140c80bfb: mov qword ptr [r10 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t842;
    *(uint8_t*)0x7fff001feff6 = t843;
    *(uint8_t*)0x7fff001feff5 = t844;
    *(uint8_t*)0x7fff001feff4 = t845;
    *(uint8_t*)0x7fff001feff3 = t846;
    *(uint8_t*)0x7fff001feff2 = t847;
    *(uint8_t*)0x7fff001feff1 = t848;
    *(uint64_t*)0x7fff001feff0 = v10474;

    // 0x140401d07: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x140401d0b;

    // 0x140499266: call 0x14038d063
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x49;
    *(uint8_t*)0x7fff001fee31 = 0x92;
    *(uint64_t*)0x7fff001fee30 = 0x14049926b;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee47 = t849;
    *(uint8_t*)0x7fff001fee46 = t850;
    *(uint8_t*)0x7fff001fee45 = t851;
    *(uint8_t*)0x7fff001fee44 = t852;
    *(uint8_t*)0x7fff001fee43 = t853;
    *(uint8_t*)0x7fff001fee42 = t854;
    *(uint8_t*)0x7fff001fee41 = t855;
    *(uint64_t*)0x7fff001fee40 = v10683;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v10689;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee87 = t856;
    *(uint8_t*)0x7fff001fee86 = t857;
    *(uint8_t*)0x7fff001fee85 = t858;
    *(uint8_t*)0x7fff001fee84 = t859;
    *(uint8_t*)0x7fff001fee83 = t860;
    *(uint8_t*)0x7fff001fee82 = t861;
    *(uint8_t*)0x7fff001fee81 = t862;
    *(uint64_t*)0x7fff001fee80 = v10693;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t863;
    *(uint8_t*)0x7fff001fee8e = t864;
    *(uint8_t*)0x7fff001fee8d = t865;
    *(uint8_t*)0x7fff001fee8c = t866;
    *(uint8_t*)0x7fff001fee8b = t867;
    *(uint8_t*)0x7fff001fee8a = t868;
    *(uint8_t*)0x7fff001fee89 = t869;
    *(uint64_t*)0x7fff001fee88 = v10695;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = t870;
    *(uint8_t*)0x7fff001feec6 = t871;
    *(uint8_t*)0x7fff001feec5 = t872;
    *(uint8_t*)0x7fff001feec4 = t873;
    *(uint8_t*)0x7fff001feec3 = t874;
    *(uint8_t*)0x7fff001feec2 = t875;
    *(uint8_t*)0x7fff001feec1 = t876;
    *(uint64_t*)0x7fff001feec0 = v10703;

    // 0x14038d0a3: push rax
    *(uint8_t*)0x7fff001fee2f = t877;
    *(uint8_t*)0x7fff001fee2e = t878;
    *(uint8_t*)0x7fff001fee2d = t879;
    *(uint8_t*)0x7fff001fee2c = t880;
    *(uint8_t*)0x7fff001fee2b = t881;
    *(uint8_t*)0x7fff001fee2a = t882;
    *(uint8_t*)0x7fff001fee29 = t883;
    *(uint64_t*)0x7fff001fee28 = v10715;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10969;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d0b8: push rax
    *(uint8_t*)0x7fff001fee2f = t884;
    *(uint8_t*)0x7fff001fee2e = t885;
    *(uint8_t*)0x7fff001fee2d = t886;
    *(uint8_t*)0x7fff001fee2c = t887;
    *(uint8_t*)0x7fff001fee2b = t888;
    *(uint8_t*)0x7fff001fee2a = t889;
    *(uint8_t*)0x7fff001fee29 = t890;
    *(uint64_t*)0x7fff001fee28 = v10983;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xef;
    *(uint64_t*)0x7fff001feee0 = v11017;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x38;
    *(uint8_t*)0x7fff001fee29 = 0xd0;
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee27 = t891;
    *(uint8_t*)0x7fff001fee26 = t892;
    *(uint8_t*)0x7fff001fee25 = t893;
    *(uint8_t*)0x7fff001fee24 = t894;
    *(uint8_t*)0x7fff001fee23 = t895;
    *(uint8_t*)0x7fff001fee22 = t896;
    *(uint8_t*)0x7fff001fee21 = t897;
    *(uint64_t*)0x7fff001fee20 = v11030;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee1f = t898;
    *(uint8_t*)0x7fff001fee1e = t899;
    *(uint8_t*)0x7fff001fee1d = t900;
    *(uint8_t*)0x7fff001fee1c = t901;
    *(uint8_t*)0x7fff001fee1b = t902;
    *(uint8_t*)0x7fff001fee1a = t903;
    *(uint8_t*)0x7fff001fee19 = t904;
    *(uint64_t*)0x7fff001fee18 = v10733;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x3d;
    *(uint64_t*)0x7fff001feef8 = v11092;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v10713;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef2f = t905;
    *(uint8_t*)0x7fff001fef2e = t906;
    *(uint8_t*)0x7fff001fef2d = t907;
    *(uint8_t*)0x7fff001fef2c = t908;
    *(uint8_t*)0x7fff001fef2b = t909;
    *(uint8_t*)0x7fff001fef2a = t910;
    *(uint8_t*)0x7fff001fef29 = t911;
    *(uint64_t*)0x7fff001fef28 = v11108;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef37 = t912;
    *(uint8_t*)0x7fff001fef36 = t913;
    *(uint8_t*)0x7fff001fef35 = t914;
    *(uint8_t*)0x7fff001fef34 = t915;
    *(uint8_t*)0x7fff001fef33 = t916;
    *(uint8_t*)0x7fff001fef32 = t917;
    *(uint8_t*)0x7fff001fef31 = t918;
    *(uint64_t*)0x7fff001fef30 = v10717;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef3f = t919;
    *(uint8_t*)0x7fff001fef3e = t920;
    *(uint8_t*)0x7fff001fef3d = t921;
    *(uint8_t*)0x7fff001fef3c = t922;
    *(uint8_t*)0x7fff001fef3b = t923;
    *(uint8_t*)0x7fff001fef3a = t924;
    *(uint8_t*)0x7fff001fef39 = t925;
    *(uint64_t*)0x7fff001fef38 = v10719;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v10721;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef5f = t926;
    *(uint8_t*)0x7fff001fef5e = t927;
    *(uint8_t*)0x7fff001fef5d = t928;
    *(uint8_t*)0x7fff001fef5c = t929;
    *(uint8_t*)0x7fff001fef5b = t930;
    *(uint8_t*)0x7fff001fef5a = t931;
    *(uint8_t*)0x7fff001fef59 = t932;
    *(uint64_t*)0x7fff001fef58 = v10725;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v10727;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef8f = t933;
    *(uint8_t*)0x7fff001fef8e = t934;
    *(uint8_t*)0x7fff001fef8d = t935;
    *(uint8_t*)0x7fff001fef8c = t936;
    *(uint8_t*)0x7fff001fef8b = t937;
    *(uint8_t*)0x7fff001fef8a = t938;
    *(uint8_t*)0x7fff001fef89 = t939;
    *(uint64_t*)0x7fff001fef88 = v11105;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef97 = t940;
    *(uint8_t*)0x7fff001fef96 = t941;
    *(uint8_t*)0x7fff001fef95 = t942;
    *(uint8_t*)0x7fff001fef94 = t943;
    *(uint8_t*)0x7fff001fef93 = t944;
    *(uint8_t*)0x7fff001fef92 = t945;
    *(uint8_t*)0x7fff001fef91 = t946;
    *(uint64_t*)0x7fff001fef90 = v10735;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefaf = t947;
    *(uint8_t*)0x7fff001fefae = t948;
    *(uint8_t*)0x7fff001fefad = t949;
    *(uint8_t*)0x7fff001fefac = t950;
    *(uint8_t*)0x7fff001fefab = t951;
    *(uint8_t*)0x7fff001fefaa = t952;
    *(uint8_t*)0x7fff001fefa9 = t953;
    *(uint64_t*)0x7fff001fefa8 = v10739;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x140499275: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v11379;

    // 0x142b253a6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee3f = 0x15;
    *(uint8_t*)0x7fff001fee3e = 0xac;
    *(uint8_t*)0x7fff001fee3d = 0x7d;
    *(uint8_t*)0x7fff001fee3c = 0xc;
    *(uint8_t*)0x7fff001fee3b = 0xff;
    *(uint8_t*)0x7fff001fee3a = 0x5a;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = v11412;

    // 0x142b253aa: mov dword ptr [r12 + 0x198], 0x46382003
    *(uint8_t*)0x7fff001fefd3 = 0x46;
    *(uint8_t*)0x7fff001fefd2 = 0x38;
    *(uint8_t*)0x7fff001fefd1 = 0x20;
    *(uint8_t*)0x7fff001fefd0 = 0x3;
    *(uint32_t*)0x7fff001fefd0 = 0x46382003;

    // 0x142b253c0: mov qword ptr [r12 + 0x19c], rdx
    *(uint8_t*)0x7fff001fefdb = 0x2f;
    *(uint8_t*)0x7fff001fefda = 0x8;
    *(uint8_t*)0x7fff001fefd9 = 0xee;
    *(uint8_t*)0x7fff001fefd7 = 0xfb;
    *(uint8_t*)0x7fff001fefd6 = 0xad;
    *(uint8_t*)0x7fff001fefd5 = 0x3d;
    *(uint64_t*)0x7fff001fefd4 = v11438;

    // 0x142b253d2: mov qword ptr [r12 + 0x1a4], rdx
    *(uint8_t*)0x7fff001fefe3 = 0x82;
    *(uint8_t*)0x7fff001fefe2 = 0x1d;
    *(uint8_t*)0x7fff001fefe1 = 0x80;
    *(uint8_t*)0x7fff001fefdf = 0x42;
    *(uint8_t*)0x7fff001fefde = 0xcd;
    *(uint8_t*)0x7fff001fefdd = 0x5e;
    *(uint64_t*)0x7fff001fefdc = v11451;

    // 0x142b253e7: mov qword ptr [r12 + 0x1ac], rdx
    *(uint8_t*)0x7fff001fefeb = 0xf2;
    *(uint8_t*)0x7fff001fefea = 0x4d;
    *(uint8_t*)0x7fff001fefe9 = 0x31;
    *(uint8_t*)0x7fff001fefe7 = 0xd5;
    *(uint8_t*)0x7fff001fefe6 = 0xed;
    *(uint8_t*)0x7fff001fefe5 = 0x40;
    *(uint64_t*)0x7fff001fefe4 = v11466;

    // 0x1427655ef: push rbp
    *(uint8_t*)0x7fff001fee27 = t926;
    *(uint8_t*)0x7fff001fee26 = t927;
    *(uint8_t*)0x7fff001fee25 = t928;
    *(uint8_t*)0x7fff001fee24 = t929;
    *(uint8_t*)0x7fff001fee23 = t930;
    *(uint8_t*)0x7fff001fee22 = t931;
    *(uint8_t*)0x7fff001fee21 = t932;
    *(uint64_t*)0x7fff001fee20 = v10725;

    // 0x1427655fe: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febbf = 0x15;
    *(uint8_t*)0x7fff001febbe = 0xac;
    *(uint8_t*)0x7fff001febbd = 0x7d;
    *(uint8_t*)0x7fff001febbc = 0xc;
    *(uint8_t*)0x7fff001febbb = 0xff;
    *(uint8_t*)0x7fff001febba = 0x5a;
    *(uint8_t*)0x7fff001febb9 = 0xea;
    *(uint64_t*)0x7fff001febb8 = v11527;

    // 0x14276560a: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec3f = t954;
    *(uint8_t*)0x7fff001fec3e = t955;
    *(uint8_t*)0x7fff001fec3d = t956;
    *(uint8_t*)0x7fff001fec3c = t957;
    *(uint8_t*)0x7fff001fec3b = t958;
    *(uint8_t*)0x7fff001fec3a = t959;
    *(uint8_t*)0x7fff001fec39 = t960;
    *(uint64_t*)0x7fff001fec38 = v11540;

    // 0x142765616: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11553;

    // 0x14276563d: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec57 = t961;
    *(uint8_t*)0x7fff001fec56 = t962;
    *(uint8_t*)0x7fff001fec55 = t963;
    *(uint8_t*)0x7fff001fec54 = t964;
    *(uint8_t*)0x7fff001fec53 = t965;
    *(uint8_t*)0x7fff001fec52 = t966;
    *(uint8_t*)0x7fff001fec51 = t967;
    *(uint64_t*)0x7fff001fec50 = v11566;

    // 0x142765650: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x17f9f50bf1bea9fc;

    // 0x142765657: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x142765666: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5bb2659c4ad8304c;

    // 0x14276566d: mov dword ptr [rbp - 0x88], edi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x14276567d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x5bb2659c4ad8304b;

    // 0x142765683: mov byte ptr [rbp - 0x1d8], cl
    *(uint8_t*)0x7fff001fec48 = 0x0;

    // 0x1427656a1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed87 = t968;
    *(uint8_t*)0x7fff001fed86 = t969;
    *(uint8_t*)0x7fff001fed85 = t970;
    *(uint8_t*)0x7fff001fed84 = t971;
    *(uint8_t*)0x7fff001fed83 = t972;
    *(uint8_t*)0x7fff001fed82 = t973;
    *(uint8_t*)0x7fff001fed81 = t974;
    *(uint64_t*)0x7fff001fed80 = v11680;

    // 0x1427656b0: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xef;
    *(uint64_t*)0x7fff001fed58 = v11693;

    // 0x1427656c7: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fedcf = t975;
    *(uint8_t*)0x7fff001fedce = t976;
    *(uint8_t*)0x7fff001fedcd = t977;
    *(uint8_t*)0x7fff001fedcc = t978;
    *(uint8_t*)0x7fff001fedcb = t979;
    *(uint8_t*)0x7fff001fedca = t980;
    *(uint8_t*)0x7fff001fedc9 = t981;
    *(uint64_t*)0x7fff001fedc8 = v11708;

    // 0x1427656d3: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb4f = t982;
    *(uint8_t*)0x7fff001feb4e = t983;
    *(uint8_t*)0x7fff001feb4d = t984;
    *(uint8_t*)0x7fff001feb4c = t985;
    *(uint8_t*)0x7fff001feb4b = t986;
    *(uint8_t*)0x7fff001feb4a = t987;
    *(uint8_t*)0x7fff001feb49 = t988;
    *(uint64_t*)0x7fff001feb48 = v11721;

    // 0x1427656e2: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec47 = t989;
    *(uint8_t*)0x7fff001fec46 = t990;
    *(uint8_t*)0x7fff001fec45 = t991;
    *(uint8_t*)0x7fff001fec44 = t992;
    *(uint8_t*)0x7fff001fec43 = t993;
    *(uint8_t*)0x7fff001fec42 = t994;
    *(uint8_t*)0x7fff001fec41 = t995;
    *(uint64_t*)0x7fff001fec40 = v11734;

    // 0x1427656f9: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v11749;

    // 0x142765708: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v11762;

    // 0x142765717: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001feda7 = t996;
    *(uint8_t*)0x7fff001feda6 = t997;
    *(uint8_t*)0x7fff001feda5 = t998;
    *(uint8_t*)0x7fff001feda4 = t999;
    *(uint8_t*)0x7fff001feda3 = t1000;
    *(uint8_t*)0x7fff001feda2 = t1001;
    *(uint8_t*)0x7fff001feda1 = t1002;
    *(uint64_t*)0x7fff001feda0 = v11775;

    // 0x142765723: mov qword ptr [rbp - 0x410], rsi
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v11788;

    // 0x142765732: mov qword ptr [rbp - 0x408], rsi
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v11801;

    // 0x142765741: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x46;
    *(uint8_t*)0x7fff001feb62 = 0x38;
    *(uint8_t*)0x7fff001feb61 = 0x20;
    *(uint64_t*)0x7fff001feb60 = v11814;

    // 0x142765750: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febe7 = 0x2f;
    *(uint8_t*)0x7fff001febe6 = 0x8;
    *(uint8_t*)0x7fff001febe5 = 0xee;
    *(uint8_t*)0x7fff001febe4 = 0xee;
    *(uint8_t*)0x7fff001febe3 = 0xfb;
    *(uint8_t*)0x7fff001febe2 = 0xad;
    *(uint8_t*)0x7fff001febe1 = 0x3d;
    *(uint64_t*)0x7fff001febe0 = v11827;

    // 0x14276575f: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febdf = 0x82;
    *(uint8_t*)0x7fff001febde = 0x1d;
    *(uint8_t*)0x7fff001febdd = 0x80;
    *(uint8_t*)0x7fff001febdc = 0x1;
    *(uint8_t*)0x7fff001febdb = 0x42;
    *(uint8_t*)0x7fff001febda = 0xcd;
    *(uint8_t*)0x7fff001febd9 = 0x5e;
    *(uint64_t*)0x7fff001febd8 = v11840;

    // 0x1427657b6: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed8f = 0xf2;
    *(uint8_t*)0x7fff001fed8e = 0x4d;
    *(uint8_t*)0x7fff001fed8d = 0x31;
    *(uint8_t*)0x7fff001fed8c = 0x80;
    *(uint8_t*)0x7fff001fed8b = 0xd5;
    *(uint8_t*)0x7fff001fed8a = 0xed;
    *(uint8_t*)0x7fff001fed89 = 0x40;
    *(uint64_t*)0x7fff001fed88 = v11857;

    // 0x1427657dd: mov qword ptr [rbp - 0x140], r11
    *(uint64_t*)0x7fff001fece0 = v11674;

    // 0x1427657ea: mov qword ptr [rbp - 0x2e0], rdi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x1;
    *(uint8_t*)0x7fff001feb43 = 0x40;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x3d;
    *(uint64_t*)0x7fff001feb40 = v11706;

    // 0x142765834: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v12050;

    // 0x142765847: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v12074;

    // 0x14276585a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12108;

    // 0x142765875: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v12151;

    // 0x142765895: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v12196;

    // 0x1427658a6: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12070;

    // 0x1427658ae: mov qword ptr [rbp - 0x3d8], rsi
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v12241;

    // 0x1427658f3: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v12309;

    // 0x14276596d: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed07 = t1003;
    *(uint8_t*)0x7fff001fed06 = t1004;
    *(uint8_t*)0x7fff001fed05 = t1005;
    *(uint8_t*)0x7fff001fed04 = t1006;
    *(uint8_t*)0x7fff001fed03 = t1007;
    *(uint8_t*)0x7fff001fed02 = t1008;
    *(uint8_t*)0x7fff001fed01 = t1009;
    *(uint64_t*)0x7fff001fed00 = v12471;

    // 0x14276597b: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v12492;

    // 0x14276598c: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v12512;

    // 0x142765996: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12046;

    // 0x1427659a1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v12545;

    // 0x1427659b3: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v12567;

    // 0x1427659cb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427659d1: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v12616;

    // 0x1427659ec: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12353;

    // 0x142765a27: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed2f = 0x2d;
    *(uint8_t*)0x7fff001fed2e = 0x79;
    *(uint8_t*)0x7fff001fed2d = 0x9d;
    *(uint8_t*)0x7fff001fed2c = 0x66;
    *(uint64_t*)0x7fff001fed28 = v12414;

    // 0x142765a3c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765a42: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v12748;

    // 0x142765a4f: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001fed90 = v12761;

    // 0x142765a85: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x142765aa0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765aa7: mov qword ptr [rbp - 0x388], rdi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v12876;

    // 0x142765ab2: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x142765ab9: mov qword ptr [rbp - 0x3e0], r11
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v12898;

    // 0x142765b00: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v12982;

    // 0x142765b12: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee00 = v13015;

    // 0x142765b35: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765b3e: mov byte ptr [rbp - 0xf], dil
    *(uint8_t*)0x7fff001fee11 = 0x0;

    // 0x142765b42: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765b54: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v13135;

    // 0x142765b86: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765b90: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765b9a: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765bb3: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v13298;

    // 0x142765be5: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v13360;

    // 0x142765c19: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765c1e: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765c32: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13491;

    // 0x142765c64: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765c6b: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765c76: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765c8d: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v13657;

    // 0x142765cb3: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed78 = v13693;

    // 0x142765cee: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fede8 = v12972;

    // 0x142765cfd: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fedf0 = v13054;

    // 0x142765d1e: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13845;

    // 0x142765d28: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fedf8 = v13717;

    // 0x142765d30: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765d3c: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v13892;

    // 0x142765d43: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765d46: mov qword ptr [rbp - 0x250], r12
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x7f;
    *(uint8_t*)0x7fff001febd4 = 0xff;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x1f;
    *(uint8_t*)0x7fff001febd1 = 0xee;
    *(uint64_t*)0x7fff001febd0 = v11375;

    // 0x142765d61: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v13957;

    // 0x142765d8a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14010;

    // 0x142765da5: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765dac: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765dba: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765dd7: mov qword ptr [rbp - 0x3f0], rax
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v14135;

    // 0x142765dfe: mov qword ptr [rbp - 0x3c0], rdx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v14179;

    // 0x142765e20: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765e2b: mov byte ptr [rbp - 0x11], al
    *(uint8_t*)0x7fff001fee0f = 0x0;

    // 0x142765e2e: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765e49: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v14294;

    // 0x142765e72: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765e79: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765e81: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765e98: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v14444;

    // 0x142765f22: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765f28: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v14617;

    // 0x142765f34: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x142765f47: mov qword ptr [rbp - 0x210], r11
    *(uint64_t*)0x7fff001fec10 = v14473;

    // 0x142765f77: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed30 = v14591;

    // 0x142765f8c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765f92: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v14754;

    // 0x142765f9e: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x142765fdc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142765fe2: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v14851;

    // 0x142765ff1: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x142765ff9: mov dword ptr [rbp - 0xd8], edi
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x142766002: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee00 = v14889;

    // 0x14276600f: mov dword ptr [rbp - 0x178], eax
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x14276605d: mov dword ptr [rbp - 0x170], ebx
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x14276606b: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766075: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427660b9: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427660c1: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427660cc: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427660f3: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x14276610e: mov dword ptr [rbp - 0x130], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x14276612a: mov qword ptr [rbp - 0x3d0], rdi
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v15391;

    // 0x14276614c: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedb0 = v15438;

    // 0x14276615a: mov dword ptr [rbp - 0x2a4], edx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x142766160: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766166: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276617c: mov dword ptr [rbp - 0x2a0], edi
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x142766199: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fecd8 = v15571;

    // 0x1427661ab: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fecf8 = v15598;

    // 0x1427661b9: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427661c9: cmp r10b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427661cf: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427661e7: mov dword ptr [rbp - 0x29c], eax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x142766232: mov dword ptr [rbp - 0x278], edx
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x142766238: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276623e: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766252: mov dword ptr [rbp - 0x274], edx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x142766276: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276627e: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276628a: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427662a1: mov dword ptr [rbp - 0x26c], eax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x1427662e5: mov dword ptr [rbp - 0x298], edi
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x1427662eb: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427662f2: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766305: mov dword ptr [rbp - 0x294], edi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x142766327: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766337: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276633e: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766356: mov dword ptr [rbp - 0x290], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x142766381: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v16423;

    // 0x142766399: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427663a4: mov byte ptr [rbp - 0xd], bl
    *(uint8_t*)0x7fff001fee13 = 0x0;

    // 0x1427663a7: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427663c0: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v16538;

    // 0x1427663e4: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427663f4: cmp cl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427663ff: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276641c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v16683;

    // 0x14276647a: mov qword ptr [rbp - 0x3b0], rdi
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v16799;

    // 0x142766481: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766487: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276649a: mov qword ptr [rbp - 0x3a8], r8
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v16862;

    // 0x1427664cd: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427664d4: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427664df: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427664f6: mov qword ptr [rbp - 0x3a0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v17028;

    // 0x142766527: mov qword ptr [rbp - 0x328], rdx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v17078;

    // 0x142766553: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276655e: mov byte ptr [rbp - 0xc], bl
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x142766561: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276657e: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v17206;

    // 0x1427665a0: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427665b2: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427665b8: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427665cf: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17341;

    // 0x14276660e: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v17409;

    // 0x142766647: mov byte ptr [rbp - 0xe], bl
    *(uint8_t*)0x7fff001fee12 = 0x0;

    // 0x14276664a: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276664f: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766664: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v17549;

    // 0x142766692: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427666a4: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427666a9: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427666bf: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v17700;

    // 0x142766749: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276674f: mov qword ptr [rbp - 0x318], rdx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v17873;

    // 0x14276675b: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x14276676b: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v17729;

    // 0x14276679b: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec6f = 0x17;
    *(uint8_t*)0x7fff001fec6e = 0xfc;
    *(uint8_t*)0x7fff001fec6d = 0x79;
    *(uint8_t*)0x7fff001fec6c = 0xa0;
    *(uint8_t*)0x7fff001fec6b = 0x52;
    *(uint8_t*)0x7fff001fec6a = 0x95;
    *(uint8_t*)0x7fff001fec69 = 0xb5;
    *(uint64_t*)0x7fff001fec68 = v17847;

    // 0x1427667b0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427667b7: mov qword ptr [rbp - 0x310], rdi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v18010;

    // 0x1427667c3: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x1427667fe: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766804: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v18107;

    // 0x142766813: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x142766818: mov dword ptr [rbp - 0x1f0], ebx
    *(uint32_t*)0x7fff001fec30 = 0x1;

    // 0x142766821: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee00 = v18145;

    // 0x14276682c: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed10 = v18165;

    // 0x14276684d: mov qword ptr [rbp - 0x218], rcx
    *(uint64_t*)0x7fff001fec08 = v18207;

    // 0x14276686f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedb0 = v18256;

    // 0x14276688e: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed18 = v18298;

    // 0x14276689f: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427668a8: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427668cf: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed08 = v18412;

    // 0x1427668e4: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v18441;

    // 0x1427668ef: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427668f6: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766904: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276692e: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v18573;

    // 0x14276694a: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint64_t*)0x7fff001fec18 = v18611;

    // 0x14276696c: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v18665;

    // 0x142766994: mov qword ptr [rbp - 0x230], rax
    *(uint64_t*)0x7fff001febf0 = v18716;

    // 0x1427669a2: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427669ad: mov dword ptr [rbp - 0x28c], r8d
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x1427669b4: cmp r12b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427669ca: mov dword ptr [rbp - 0x288], edi
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x1427669eb: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed40 = v18851;

    // 0x142766a00: mov qword ptr [rbp - 0x228], rax
    *(uint64_t*)0x7fff001febf8 = v18880;

    // 0x142766a0e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766a1b: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766a21: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766a38: mov dword ptr [rbp - 0x284], eax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint32_t*)0x7fff001feb9c = 0x0;

    // 0x142766a81: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766a8a: mov dword ptr [rbp - 0x280], edi
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x142766a90: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766aac: mov dword ptr [rbp - 0x27c], ebx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x142766ac9: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766adb: cmp r15b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766ae3: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766b06: mov dword ptr [rbp - 0x270], eax
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x142766b5d: mov dword ptr [rbp - 0x2b0], edi
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint8_t*)0x7fff001feb70 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x142766b63: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766b69: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766b87: mov dword ptr [rbp - 0x2ac], r8d
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint32_t*)0x7fff001feb74 = 0x0;

    // 0x142766ba2: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766bb1: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766bbf: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766be4: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x142766c27: mov qword ptr [rbp - 0x378], rdi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v19782;

    // 0x142766c2e: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766c34: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766c54: mov qword ptr [rbp - 0x370], r8
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v19854;

    // 0x142766c74: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766c83: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766c8b: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766caf: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v20020;

    // 0x142766cd9: mov qword ptr [rbp - 0x320], rdx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v20061;

    // 0x142766d0b: mov byte ptr [rbp - 0xa], dl
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x142766d0e: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766d13: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766d3a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v20196;

    // 0x142766d4f: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766d61: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766d67: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766d91: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v20331;

    // 0x142766db9: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v20370;

    // 0x142766de0: mov byte ptr [rbp - 9], al
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x142766de3: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766deb: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766e12: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20498;

    // 0x142766e2a: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766e36: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766e41: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766e6c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v20648;

    // 0x142766eb4: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766ebd: mov qword ptr [rbp - 0x340], rdi
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v20770;

    // 0x142766ec4: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766ee5: mov qword ptr [rbp - 0x338], r8
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v20833;

    // 0x142766f06: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766f0d: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766f17: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766f3b: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v20995;

    // 0x142766fb5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142766fbc: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21157;

    // 0x142766fc6: mov dword ptr [rbp - 0x2b4], eax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x1;
    *(uint32_t*)0x7fff001feb6c = 0x1;

    // 0x142766ffe: mov qword ptr [rbp - 0x2e8], r9
    *(uint8_t*)0x7fff001feb3f = 0xca;
    *(uint8_t*)0x7fff001feb3e = 0x4c;
    *(uint8_t*)0x7fff001feb3d = 0x33;
    *(uint8_t*)0x7fff001feb3c = 0xef;
    *(uint8_t*)0x7fff001feb3b = 0x81;
    *(uint8_t*)0x7fff001feb3a = 0x52;
    *(uint8_t*)0x7fff001feb39 = 0x6f;
    *(uint64_t*)0x7fff001feb38 = v21131;

    // 0x142767013: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142767019: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21276;

    // 0x142767023: mov qword ptr [rbp - 0x400], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v21289;

    // 0x14276705c: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x142767074: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14276707a: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v21404;

    // 0x142767089: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x142767096: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee07 = t1010;
    *(uint8_t*)0x7fff001fee06 = t1011;
    *(uint8_t*)0x7fff001fee05 = t1012;
    *(uint8_t*)0x7fff001fee04 = t1013;
    *(uint8_t*)0x7fff001fee03 = t1014;
    *(uint8_t*)0x7fff001fee02 = t1015;
    *(uint8_t*)0x7fff001fee01 = t1016;
    *(uint64_t*)0x7fff001fee00 = v21435;

    // 0x1427670b3: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea2f = t1017;
    *(uint8_t*)0x7fff001fea2e = t1018;
    *(uint8_t*)0x7fff001fea2d = t1019;
    *(uint8_t*)0x7fff001fea2c = t1020;
    *(uint8_t*)0x7fff001fea2b = t1021;
    *(uint8_t*)0x7fff001fea2a = t1022;
    *(uint8_t*)0x7fff001fea29 = t1023;
    *(uint64_t*)0x7fff001fea28 = v21470;

    // 0x1427671c3: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001febf7 = 0xab;
    *(uint8_t*)0x7fff001febf6 = 0x14;
    *(uint8_t*)0x7fff001febf5 = 0x4a;
    *(uint8_t*)0x7fff001febf4 = 0xde;
    *(uint8_t*)0x7fff001febf3 = 0x61;
    *(uint8_t*)0x7fff001febf2 = 0xf4;
    *(uint8_t*)0x7fff001febf1 = 0x1f;
    *(uint64_t*)0x7fff001febf0 = v21776;

    // 0x1427671dc: mov byte ptr [rbp - 0xb], bl
    *(uint8_t*)0x7fff001fee15 = 0x19;

    // 0x1427671f8: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x7038dc6caed72e9;

    // 0x14276720c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21869;

    // 0x142767284: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3dc4110600bcf41;

    // 0x14276728b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v22028;

    // 0x142767298: mov dword ptr [rbp - 0x2b8], edx
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0x0;
    *(uint32_t*)0x7fff001feb68 = 0x0;

    // 0x1427672db: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeb96a15b5032866;

    // 0x1427672e2: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22134;

    // 0x1427672ec: mov dword ptr [rbp - 0x208], edx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x142767338: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x840548ffce0e62b4;

    // 0x14276733f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v22251;

    // 0x14276734c: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14276737e: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001febff = 0x7;
    *(uint8_t*)0x7fff001febfe = 0xe4;
    *(uint8_t*)0x7fff001febfd = 0x25;
    *(uint8_t*)0x7fff001febfc = 0xd9;
    *(uint8_t*)0x7fff001febfb = 0x4e;
    *(uint8_t*)0x7fff001febfa = 0x67;
    *(uint8_t*)0x7fff001febf9 = 0xc6;
    *(uint64_t*)0x7fff001febf8 = v22326;

    // 0x14276739b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22364;

    // 0x1427674a6: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v22661;

    // 0x142767545: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec0f = 0xb1;
    *(uint8_t*)0x7fff001fec0e = 0x22;
    *(uint8_t*)0x7fff001fec0d = 0xa8;
    *(uint8_t*)0x7fff001fec0c = 0xf5;
    *(uint8_t*)0x7fff001fec0b = 0xff;
    *(uint8_t*)0x7fff001fec0a = 0xb9;
    *(uint8_t*)0x7fff001fec09 = 0xda;
    *(uint64_t*)0x7fff001fec08 = v22838;

    // 0x14276760e: and r9d, esi
    *(bytes<0>*)<sym> = t1024;

    // 0x142767611: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed37 = t1025;
    *(uint8_t*)0x7fff001fed36 = t1026;
    *(uint8_t*)0x7fff001fed35 = t1027;
    *(uint8_t*)0x7fff001fed34 = t1028;
    *(uint8_t*)0x7fff001fed33 = t1029;
    *(uint8_t*)0x7fff001fed32 = t1030;
    *(uint8_t*)0x7fff001fed31 = t1031;
    *(uint64_t*)0x7fff001fed30 = v23076;

    // 0x142767652: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec17 = 0xc8;
    *(uint8_t*)0x7fff001fec16 = 0x97;
    *(uint8_t*)0x7fff001fec15 = 0xb2;
    *(uint8_t*)0x7fff001fec14 = 0x84;
    *(uint8_t*)0x7fff001fec13 = 0x6a;
    *(uint8_t*)0x7fff001fec12 = 0xe3;
    *(uint8_t*)0x7fff001fec11 = 0x25;
    *(uint64_t*)0x7fff001fec10 = v23163;

    // 0x14276766b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v23207;

    // 0x1427676f2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v23368;

    // 0x142767710: cmp r9, rcx
    *(bytes<0>*)<sym> = t1032;

    // 0x142767717: mov r8d, edi
    *(bytes<0>*)<sym> = t1033;

    // 0x14276771a: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t1034;
    *(uint32_t*)0x7fff001feddc = t1033;

    // 0x14276774c: and edi, r10d
    *(bytes<0>*)<sym> = t1035;

    // 0x14276775f: cmp r11, rcx
    *(bytes<0>*)<sym> = t1036;

    // 0x142767766: mov dword ptr [rbp - 0xf8], r8d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = t1037;

    // 0x1427677ac: cmp r13, rcx
    *(bytes<0>*)<sym> = t1038;

    // 0x1427677b3: mov r13d, r9d
    *(bytes<0>*)<sym> = t1039;

    // 0x1427677b6: mov dword ptr [rbp - 0x100], r9d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = t1039;

    // 0x1427677e2: mov ecx, r8d
    *(bytes<0>*)<sym> = t1037;

    // 0x1427677e5: and ecx, r13d
    *(bytes<0>*)<sym> = t1040;

    // 0x1427677e8: and ecx, edi
    *(bytes<0>*)<sym> = t1041;

    // 0x1427677f7: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec37 = t1042;
    *(uint8_t*)0x7fff001fec36 = t1043;
    *(uint8_t*)0x7fff001fec35 = t1044;
    *(uint8_t*)0x7fff001fec34 = t1045;
    *(uint8_t*)0x7fff001fec33 = t1046;
    *(uint8_t*)0x7fff001fec32 = t1047;
    *(uint8_t*)0x7fff001fec31 = t1048;
    *(uint64_t*)0x7fff001fec30 = v23680;

    // 0x14276783a: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t1049;

    // 0x14276786c: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed87 = t1050;
    *(uint8_t*)0x7fff001fed86 = t1051;
    *(uint8_t*)0x7fff001fed85 = t1052;
    *(uint8_t*)0x7fff001fed84 = t1053;
    *(uint8_t*)0x7fff001fed83 = t1054;
    *(uint8_t*)0x7fff001fed82 = t1055;
    *(uint8_t*)0x7fff001fed81 = t1056;
    *(uint64_t*)0x7fff001fed80 = v23833;
```
