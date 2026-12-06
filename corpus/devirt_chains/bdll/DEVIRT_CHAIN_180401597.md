# Devirtualized pseudocode — chain bdll_180401597

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180401597` |
| seed | `0x471cf229e173d049` |
| insns_emulated | `4000` |
| expected_insns | `1291` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x401980e1b0443056` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1241 |
| raw mem_writes | 6667 |
| stmts after lifting | 2781 |
| constant-only writes before fold | 1626 |
| constant-only writes after fold  | 1626 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 933 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x415880015a79ed90
   rcx = 0x52bf860ea4eb82e3
   rdx = 0x721829891384ea12
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x401980e1b0443058
```

## CSE common sub-expressions

```
    t1 = (v2809 & v2807)
    t2 = (0xb0 + v2792)
    t3 = (v2818 & v2807)
    t4 = (v2792 >> 0x29)
    t5 = zext<?>(v2842)
    t6 = (v2843 << 0x29)
    t7 = (v2851 | v2820)
    t8 = (v2902 - v2858)
    t9 = (v2916 & v2805)
   t10 = (v2936 - v2805)
   t11 = (v2938 - v3199)
   t12 = (v3214 + v3206)
   t13 = (v3199 + v2805)
   t14 = (v3228 + v3224)
   t15 = zext<?>(v4866)
   t16 = zext<?>(v4873)
   t17 = zext<?>(v4881)
   t18 = zext<?>(v4899)
   t19 = zext<?>(v4908)
   t20 = zext<?>(v4928)
   t21 = zext<?>(v4936)
   t22 = zext<?>(v4953)
   t23 = zext<?>(v4961)
   t24 = concat(extract<63:16>(v4962), (extract<15:0>(v4961) + zext<?>(v4971)))
   t25 = concat(extract<63:16>(v4954), ((extract<15:0>(v4953) + 0x772) + zext<?>(v4987)))
   t26 = zext<?>(v5001)
   t27 = zext<?>(v5010)
   t28 = zext<?>(v5018)
   t29 = concat(extract<63:8>(v5019), 0x0)
   t30 = zext<?>(v5402)
   t31 = concat(extract<63:8>(v5403), 0x0)
   t32 = (v5639 - v5637)
   t33 = (v5649 + v5637)
   t34 = zext<?>(v6203)
   t35 = zext<?>(v6206)
   t36 = zext<?>(v6214)
   t37 = zext<?>(v6217)
   t38 = (v6225 >> 0x18)
   t39 = zext<?>(v6234)
   t40 = zext<?>(v6237)
   t41 = zext<?>(v6253)
   t42 = zext<?>(v6262)
   t43 = (v6254 << 0x18)
   t44 = (v6218 | v6270)
   t45 = (v6201 >> 0x30)
   t46 = concat(extract<63:16>(v6284), (extract<15:0>(v6284) + zext<?>(v6293)))
   t47 = (v6307 & v6277)
   t48 = (v6320 + v6309)
   t49 = zext<?>(v6337)
   t50 = (v6338 << 0x30)
   t51 = (v6328 + v6340)
   t52 = (v6347 - v6078)
   t53 = (v6371 - v6195)
   t54 = (v6403 - v6421)
   t55 = (v6411 + v6421)
   t56 = (v6453 - v6455)
   t57 = (v6457 + v6465)
   t58 = (v6510 - v6497)
   t59 = (v6526 + v6518)
   t60 = (v6497 + v3477)
   t61 = (v6540 + v6536)
   t62 = (v7106 ^ v7102)
   t63 = (v7108 * v7102)
   t64 = (v7119 >> 0x3c)
   t65 = (v7128 >> 0x20)
   t66 = (v7130 >> (zext<64>(extract<7:0>(v7121)) & 0x3f))
   t67 = (v7137 ^ v7115)
   t68 = (v7152 * v7102)
   t69 = (v7165 ^ v7163)
   t70 = (v7167 * v7163)
   t71 = (v7178 >> 0x3c)
   t72 = (v7187 >> 0x20)
   t73 = (v7189 >> (zext<64>(extract<7:0>(v7180)) & 0x3f))
   t74 = (v7196 ^ v7174)
   t75 = (v7203 * v7163)
   t76 = (v7210 ^ v7159)
   t77 = concat(0x0, ((v7285 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v7289)
   t79 = (v7301 ^ v7299)
   t80 = (v7303 * v7299)
   t81 = (v7314 >> 0x3c)
   t82 = (v7323 >> 0x20)
   t83 = (v7325 >> (zext<64>(extract<7:0>(v7316)) & 0x3f))
   t84 = (v7332 ^ v7310)
   t85 = (v7383 * v7299)
   t86 = (v7390 ^ v7159)
   t87 = concat(0x7e7f164f12d558, ((v7409 == 1) ? 0x1 : 0x0))
   t88 = (v7419 ^ v7417)
   t89 = (v7421 * v7417)
   t90 = (v7432 >> 0x3c)
   t91 = (v7441 >> 0x20)
   t92 = (v7443 >> (zext<64>(extract<7:0>(v7434)) & 0x3f))
   t93 = (v7450 ^ v7428)
   t94 = (v7468 * v7417)
   t95 = concat(extract<63:8>(v7290), (((v7285 == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)))
   t96 = concat(extract<63:8>(v7290), ((((v7285 == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) & 0x1))
   t97 = (v7475 ^ v7159)
   t98 = concat(0x0, ((v7515 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v7519)
  t100 = (v7531 ^ v7529)
  t101 = (v7533 * v7529)
  t102 = (v7544 >> 0x3c)
  t103 = (v7553 >> 0x20)
  t104 = (v7555 >> (zext<64>(extract<7:0>(v7546)) & 0x3f))
  t105 = (v7562 ^ v7540)
  t106 = (v7582 * v7529)
  t107 = (v7589 ^ v7159)
  t108 = (v7611 - v7144)
  t109 = (v7613 - v7621)
  t110 = (v7635 ^ v7631)
  t111 = (v7637 * v7631)
  t112 = (v7648 >> 0x3c)
  t113 = (v7657 >> 0x20)
  t114 = (v7659 >> (zext<64>(extract<7:0>(v7650)) & 0x3f))
  t115 = (v7673 + v7623)
  t116 = (v7666 ^ v7644)
  t117 = (v7683 * v7631)
  t118 = (v7696 ^ v7694)
  t119 = (v7700 * v7694)
  t120 = (v7711 >> 0x3c)
  t121 = (v7720 >> 0x20)
  t122 = (v7722 >> (zext<64>(extract<7:0>(v7713)) & 0x3f))
  t123 = (v7729 ^ v7707)
  t124 = (v7736 * v7694)
  t125 = (v7690 ^ v7743)
  t126 = (v7754 ^ v7747)
  t127 = (v7633 ^ v7763)
  t128 = (v7765 * v7763)
  t129 = (v7776 >> 0x3c)
  t130 = (v7785 >> 0x20)
  t131 = (v7787 >> (zext<64>(extract<7:0>(v7778)) & 0x3f))
  t132 = (v7794 ^ v7772)
  t133 = (v7801 * v7763)
  t134 = (v7808 ^ v7743)
  t135 = (v7821 ^ v7819)
  t136 = (v7823 * v7819)
  t137 = (v7834 >> 0x3c)
  t138 = (v7843 >> 0x20)
  t139 = (v7845 >> (zext<64>(extract<7:0>(v7836)) & 0x3f))
  t140 = (v7859 ^ v7812)
  t141 = (v7861 | v7756)
  t142 = (v7852 ^ v7830)
  t143 = (v7875 * v7819)
  t144 = (v7882 ^ v7743)
  t145 = (v7893 ^ v7886)
  t146 = zext<?>(v7903)
  t147 = zext<?>(v7906)
  t148 = (v7675 * v7907)
  t149 = (v7621 + v7925)
  t150 = (v7940 + v7144)
  t151 = (v7950 - v7942)
  t152 = (v7895 | v7868)
  t153 = concat(0x0, ((v7989 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v8012)
  t155 = zext<?>(v8024)
  t156 = zext<?>(v8033)
  t157 = zext<?>(v8042)
  t158 = (v8047 * v8043)
  t159 = (v7698 + v8053)
  t160 = (v8053 - v8057)
  t161 = (v8049 + v8061)
  t162 = (v8077 + v8061)
  t163 = (v8061 + v7698)
  t164 = (v8095 ^ v8097)
  t165 = (v8099 * v8097)
  t166 = (v8110 >> 0x3c)
  t167 = (v8119 >> 0x20)
  t168 = (v8121 >> (zext<64>(extract<7:0>(v8112)) & 0x3f))
  t169 = (v8128 ^ v8106)
  t170 = (v8135 * v8097)
  t171 = (v8142 ^ v7743)
  t172 = (v8164 - v7144)
  t173 = (v8166 - v7248)
  t174 = (v8174 - v7925)
  t175 = (v8198 + v8190)
  t176 = (v7942 + v3041)
  t177 = (v8216 + v8246)
  t178 = (v8314 >> 0x3a)
  t179 = (v8323 - v8316)
  t180 = (v8325 * v8351)
  t181 = (v8369 + v8316)
  t182 = (v8057 + v8407)
  t183 = (v8413 - v8420)
  t184 = (v8436 + v8428)
  t185 = (v8079 - v8407)
  t186 = (v8087 - v8407)
  t187 = (v8476 - v8494)
  t188 = (v8484 + v8494)
  t189 = (v8514 + v8506)
  t190 = (v8498 * v8526)
  t191 = (v8516 + v8533)
  t192 = (v8569 - v8560)
  t193 = (v8579 + v8571)
  t194 = (v8581 * v8351)
  t195 = (v8591 + v8599)
  t196 = (v8624 - v8622)
  t197 = (v8626 * v8351)
  t198 = (v8634 + v8622)
  t199 = (v8526 | v8492)
  t200 = (v8749 * v8757)
  t201 = (v8784 + v8764)
  t202 = zext<?>(v8908)
  t203 = concat(extract<63:8>(v8909), (((v7515 == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)))
  t204 = concat(extract<63:8>(v8909), ((((v7515 == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) & 0x1))
  t205 = zext<?>(v8926)
  t206 = zext<?>(v8929)
  t207 = zext<?>(v8932)
  t208 = zext<?>(v8949)
  t209 = (v8832 * v8966)
  t210 = (v8966 * v8824)
  t211 = extract<127:64>((zext<?>(v8966) * 0x817f66532e23638e))
  t212 = (v8978 + v8973)
  t213 = (v8977 + v3003)
  t214 = (v8982 + zext<?>(v8992))
  t215 = (v9079 - v9071)
  t216 = (v9121 + v9113)
  t217 = (v9123 * v9140)
  t218 = (v9154 - v9142)
  t219 = (v9170 + v9162)
  t220 = (v9180 + v9142)
  t221 = (v9196 + v9188)
  t222 = (v9257 + v8146)
  t223 = (v9295 + v9287)
  t224 = (v9414 * v9140)
  t225 = (v9410 - v9422)
  t226 = (v9434 + v9426)
  t227 = (v9456 + v9422)
  t228 = (v9480 + v9472)
  t229 = (v9482 + v8256)
  t230 = zext<?>(v9582)
  t231 = (v9659 << 0x19)
  t232 = (v9663 | v9540)
  t233 = (v9679 * v9677)
  t234 = (v9685 >> 0x20)
  t235 = (v9694 >> 0x3c)
  t236 = (v9687 >> (zext<64>(extract<7:0>(v9696)) & 0x3f))
  t237 = (v9703 ^ v9681)
  t238 = (v9712 * v9677)
  t239 = (v9719 ^ v9670)
  t240 = (v9710 << 0x3a)
  t241 = (v9730 | v9661)
  t242 = (v9754 * v9723)
  t243 = (v9670 ^ v9760)
  t244 = (v9762 ^ v9756)
  t245 = (v9776 * v9723)
  t246 = (v9782 ^ v9778)
  t247 = (v9791 * v9723)
  t248 = (v9797 - v9793)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2050)
  t257 = extract<55:48>(v2050)
  t258 = extract<47:40>(v2050)
  t259 = extract<39:32>(v2050)
  t260 = extract<31:24>(v2050)
  t261 = extract<23:16>(v2050)
  t262 = extract<15:8>(v2050)
  t263 = extract<63:56>(v2056)
  t264 = extract<55:48>(v2056)
  t265 = extract<47:40>(v2056)
  t266 = extract<39:32>(v2056)
  t267 = extract<31:24>(v2056)
  t268 = extract<23:16>(v2056)
  t269 = extract<15:8>(v2056)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2055)
  t285 = extract<55:48>(v2055)
  t286 = extract<47:40>(v2055)
  t287 = extract<39:32>(v2055)
  t288 = extract<31:24>(v2055)
  t289 = extract<23:16>(v2055)
  t290 = extract<15:8>(v2055)
  t291 = extract<63:56>(v2054)
  t292 = extract<55:48>(v2054)
  t293 = extract<47:40>(v2054)
  t294 = extract<39:32>(v2054)
  t295 = extract<31:24>(v2054)
  t296 = extract<23:16>(v2054)
  t297 = extract<15:8>(v2054)
  t298 = extract<63:56>(v2051)
  t299 = extract<55:48>(v2051)
  t300 = extract<47:40>(v2051)
  t301 = extract<39:32>(v2051)
  t302 = extract<31:24>(v2051)
  t303 = extract<23:16>(v2051)
  t304 = extract<15:8>(v2051)
  t305 = extract<63:56>(v2247)
  t306 = extract<55:48>(v2247)
  t307 = extract<47:40>(v2247)
  t308 = extract<39:32>(v2247)
  t309 = extract<31:24>(v2247)
  t310 = extract<23:16>(v2247)
  t311 = extract<15:8>(v2247)
  t312 = extract<63:56>(v2058)
  t313 = extract<55:48>(v2058)
  t314 = extract<47:40>(v2058)
  t315 = extract<39:32>(v2058)
  t316 = extract<31:24>(v2058)
  t317 = extract<23:16>(v2058)
  t318 = extract<15:8>(v2058)
  t319 = extract<63:56>(v2053)
  t320 = extract<55:48>(v2053)
  t321 = extract<47:40>(v2053)
  t322 = extract<39:32>(v2053)
  t323 = extract<31:24>(v2053)
  t324 = extract<23:16>(v2053)
  t325 = extract<15:8>(v2053)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2792)
  t334 = extract<55:48>(v2792)
  t335 = extract<47:40>(v2792)
  t336 = extract<39:32>(v2792)
  t337 = extract<31:24>(v2792)
  t338 = extract<23:16>(v2792)
  t339 = extract<15:8>(v2792)
  t340 = (v2820 - v2811)
  t341 = (extract<31:0>(v2827) + zext<?>(v2836))
  t342 = extract<63:56>(v2918)
  t343 = extract<55:48>(v2918)
  t344 = extract<47:40>(v2918)
  t345 = extract<39:32>(v2918)
  t346 = extract<31:24>(v2918)
  t347 = extract<23:16>(v2918)
  t348 = extract<15:8>(v2918)
  t349 = extract<63:56>(v2805)
  t350 = extract<55:48>(v2805)
  t351 = extract<47:40>(v2805)
  t352 = extract<39:32>(v2805)
  t353 = extract<31:24>(v2805)
  t354 = extract<23:16>(v2805)
  t355 = extract<15:8>(v2805)
  t356 = extract<63:56>(v3054)
  t357 = extract<55:48>(v3054)
  t358 = extract<47:40>(v3054)
  t359 = extract<39:32>(v3054)
  t360 = extract<31:24>(v3054)
  t361 = extract<23:16>(v3054)
  t362 = extract<15:8>(v3054)
  t363 = extract<63:56>(v3080)
  t364 = extract<55:48>(v3080)
  t365 = extract<47:40>(v3080)
  t366 = extract<39:32>(v3080)
  t367 = extract<31:24>(v3080)
  t368 = extract<23:16>(v3080)
  t369 = extract<15:8>(v3080)
  t370 = extract<63:56>(v3093)
  t371 = extract<55:48>(v3093)
  t372 = extract<47:40>(v3093)
  t373 = extract<39:32>(v3093)
  t374 = extract<31:24>(v3093)
  t375 = extract<23:16>(v3093)
  t376 = extract<15:8>(v3093)
  t377 = extract<63:56>(v3106)
  t378 = extract<55:48>(v3106)
  t379 = extract<47:40>(v3106)
  t380 = extract<39:32>(v3106)
  t381 = extract<31:24>(v3106)
  t382 = extract<23:16>(v3106)
  t383 = extract<15:8>(v3106)
  t384 = extract<63:56>(v3132)
  t385 = extract<55:48>(v3132)
  t386 = extract<47:40>(v3132)
  t387 = extract<39:32>(v3132)
  t388 = extract<31:24>(v3132)
  t389 = extract<23:16>(v3132)
  t390 = extract<15:8>(v3132)
  t391 = (extract<31:0>(v3080) * 0xb3351583)
  t392 = (0xee455c92 & v4866)
  t393 = extract<31:0>((v4623 + v4867))
  t394 = extract<63:56>(v4867)
  t395 = extract<55:48>(v4867)
  t396 = extract<47:40>(v4867)
  t397 = extract<39:32>(v4867)
  t398 = extract<31:24>(v4866)
  t399 = extract<23:16>(v4866)
  t400 = extract<15:8>(v4866)
  t401 = (v4881 - v4873)
  t402 = (v4899 - v4873)
  t403 = (v4881 & 0x1fffff)
  t404 = (v4908 & 0x1fffff)
  t405 = (v4866 >> 0x15)
  t406 = (v4873 >> 0x14)
  t407 = (v4928 - v4936)
  t408 = (v4928 - 0x55c92)
  t409 = (extract<31:0>(v4993) - extract<31:0>(v4977))
  t410 = (v5001 << 0x15)
  t411 = (v5010 | v4936)
  t412 = extract<31:24>(v5018)
  t413 = extract<23:16>(v5018)
  t414 = extract<15:8>(v5018)
  t415 = extract<31:0>(v5345)
  t416 = extract<63:56>(v5653)
  t417 = extract<55:48>(v5653)
  t418 = extract<47:40>(v5653)
  t419 = extract<39:32>(v5653)
  t420 = extract<31:24>(v5653)
  t421 = extract<23:16>(v5653)
  t422 = extract<15:8>(v5653)
  t423 = extract<31:0>(v6201)
  t424 = (v6203 & 0xffffff)
  t425 = extract<31:0>((0x58 + v6201))
  t426 = (v6214 & 0xffffff)
  t427 = extract<31:0>(v6227)
  t428 = (v6234 & 0xffffff)
  t429 = (v6217 - v6206)
  t430 = (extract<31:0>(v6227) + zext<?>(v6247))
  t431 = (0xffffff & v6253)
  t432 = (v6262 - v6237)
  t433 = (extract<15:0>(v6284) + zext<?>(v6293))
  t434 = zext<?>(v6336)
  t435 = (v7263 - v7270)
  t436 = extract<31:0>(v7287)
  t437 = (v7394 - v7401)
  t438 = (v7493 - v7500)
  t439 = extract<31:0>(v7517)
  t440 = extract<63:56>(v6588)
  t441 = extract<55:48>(v6588)
  t442 = extract<47:40>(v6588)
  t443 = extract<39:32>(v6588)
  t444 = extract<31:24>(v6588)
  t445 = extract<23:16>(v6588)
  t446 = extract<15:8>(v6588)
  t447 = extract<63:56>(v7593)
  t448 = extract<55:48>(v7593)
  t449 = extract<47:40>(v7593)
  t450 = extract<39:32>(v7593)
  t451 = extract<31:24>(v7593)
  t452 = extract<23:16>(v7593)
  t453 = extract<15:8>(v7593)
  t454 = ((((v7285 == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) & 0x1)
  t455 = zext<?>(v7902)
  t456 = (v7903 & v7519)
  t457 = extract<63:56>(v7907)
  t458 = extract<55:48>(v7907)
  t459 = extract<47:40>(v7907)
  t460 = extract<39:32>(v7907)
  t461 = extract<31:24>(v7906)
  t462 = extract<23:16>(v7906)
  t463 = extract<15:8>(v7906)
  t464 = (0x5f482537 * v4866)
  t465 = (0x690b4583 + v8012)
  t466 = (v8024 + 0x887591e4)
  t467 = extract<63:56>(v8146)
  t468 = extract<55:48>(v8146)
  t469 = extract<47:40>(v8146)
  t470 = extract<39:32>(v8146)
  t471 = extract<31:24>(v8146)
  t472 = extract<23:16>(v8146)
  t473 = extract<15:8>(v8146)
  t474 = extract<63:56>(v8256)
  t475 = extract<55:48>(v8256)
  t476 = extract<47:40>(v8256)
  t477 = extract<39:32>(v8256)
  t478 = extract<31:24>(v8256)
  t479 = extract<23:16>(v8256)
  t480 = extract<15:8>(v8256)
  t481 = extract<63:56>(v8373)
  t482 = extract<55:48>(v8373)
  t483 = extract<47:40>(v8373)
  t484 = extract<39:32>(v8373)
  t485 = extract<31:24>(v8373)
  t486 = extract<23:16>(v8373)
  t487 = extract<15:8>(v8373)
  t488 = extract<63:56>(v8537)
  t489 = extract<55:48>(v8537)
  t490 = extract<47:40>(v8537)
  t491 = extract<39:32>(v8537)
  t492 = extract<31:24>(v8537)
  t493 = extract<23:16>(v8537)
  t494 = extract<15:8>(v8537)
  t495 = extract<63:56>(v8603)
  t496 = extract<55:48>(v8603)
  t497 = extract<47:40>(v8603)
  t498 = extract<39:32>(v8603)
  t499 = extract<31:24>(v8603)
  t500 = extract<23:16>(v8603)
  t501 = extract<15:8>(v8603)
  t502 = extract<63:56>(v8638)
  t503 = extract<55:48>(v8638)
  t504 = extract<47:40>(v8638)
  t505 = extract<39:32>(v8638)
  t506 = extract<31:24>(v8638)
  t507 = extract<23:16>(v8638)
  t508 = extract<15:8>(v8638)
  t509 = ((((v7515 == 1) ? 0x1 : 0x0) & ((v7409 == 1) ? 0x1 : 0x0)) & 0x1)
  t510 = zext<?>(v8925)
  t511 = (v8929 & v8926)
  t512 = (v8932 | 0x1)
  t513 = extract<63:56>(v8792)
  t514 = extract<55:48>(v8792)
  t515 = extract<47:40>(v8792)
  t516 = extract<39:32>(v8792)
  t517 = extract<31:24>(v8792)
  t518 = extract<23:16>(v8792)
  t519 = extract<15:8>(v8792)
  t520 = extract<63:56>(v8998)
  t521 = extract<55:48>(v8998)
  t522 = extract<47:40>(v8998)
  t523 = extract<39:32>(v8998)
  t524 = extract<31:24>(v8998)
  t525 = extract<23:16>(v8998)
  t526 = extract<15:8>(v8998)
  t527 = extract<63:56>(v8990)
  t528 = extract<55:48>(v8990)
  t529 = extract<47:40>(v8990)
  t530 = extract<39:32>(v8990)
  t531 = extract<31:24>(v8990)
  t532 = extract<23:16>(v8990)
  t533 = extract<15:8>(v8990)
  t534 = extract<63:56>(v9212)
  t535 = extract<55:48>(v9212)
  t536 = extract<47:40>(v9212)
  t537 = extract<39:32>(v9212)
  t538 = extract<31:24>(v9212)
  t539 = extract<23:16>(v9212)
  t540 = extract<15:8>(v9212)
  t541 = concat(v9020, v9021, v9022, v9023, v9024, v9025, v9026, v9027, v9031, v9032, v9033, v9034, v9035, v9036, v9037, v9038)
  t542 = extract<63:56>(v9550)
  t543 = extract<55:48>(v9550)
  t544 = extract<47:40>(v9550)
  t545 = extract<39:32>(v9550)
  t546 = extract<31:24>(v9550)
  t547 = extract<23:16>(v9550)
  t548 = extract<15:8>(v9550)
  t549 = extract<63:56>(v9566)
  t550 = extract<55:48>(v9566)
  t551 = extract<47:40>(v9566)
  t552 = extract<39:32>(v9566)
  t553 = extract<31:24>(v9566)
  t554 = extract<23:16>(v9566)
  t555 = extract<15:8>(v9566)
  t556 = extract<63:56>(v9524)
  t557 = extract<55:48>(v9524)
  t558 = extract<47:40>(v9524)
  t559 = extract<39:32>(v9524)
  t560 = extract<31:24>(v9524)
  t561 = extract<23:16>(v9524)
  t562 = extract<15:8>(v9524)
  t563 = extract<63:56>(v9558)
  t564 = extract<55:48>(v9558)
  t565 = extract<47:40>(v9558)
  t566 = extract<39:32>(v9558)
  t567 = extract<31:24>(v9558)
  t568 = extract<23:16>(v9558)
  t569 = extract<15:8>(v9558)
  t570 = extract<7:0>(v9793)
  t571 = (0x2 * extract<7:0>(v9793))
  t572 = (0x3 * extract<7:0>(v9793))
  t573 = (0x4 * extract<7:0>(v9793))
  t574 = (0x5 * extract<7:0>(v9793))
  t575 = (0x6 * extract<7:0>(v9793))
  t576 = (0x7 * extract<7:0>(v9793))
  t577 = (0x8 * extract<7:0>(v9793))
  t578 = (0x9 * extract<7:0>(v9793))
  t579 = (0xa * extract<7:0>(v9793))
  t580 = (0xb * extract<7:0>(v9793))
  t581 = (0xc * extract<7:0>(v9793))
  t582 = (0xd * extract<7:0>(v9793))
  t583 = (0xe * extract<7:0>(v9793))
  t584 = (0xf * extract<7:0>(v9793))
  t585 = (0x10 * extract<7:0>(v9793))
  t586 = (0x11 * extract<7:0>(v9793))
  t587 = (0x12 * extract<7:0>(v9793))
  t588 = (0x13 * extract<7:0>(v9793))
  t589 = (0x14 * extract<7:0>(v9793))
  t590 = (0x15 * extract<7:0>(v9793))
  t591 = (0x16 * extract<7:0>(v9793))
  t592 = (0x17 * extract<7:0>(v9793))
  t593 = (0x18 * extract<7:0>(v9793))
  t594 = (0x19 * extract<7:0>(v9793))
  t595 = (0x1a * extract<7:0>(v9793))
  t596 = (0x1b * extract<7:0>(v9793))
  t597 = (0x1c * extract<7:0>(v9793))
  t598 = (0x1d * extract<7:0>(v9793))
  t599 = (0x1e * extract<7:0>(v9793))
  t600 = (0x1f * extract<7:0>(v9793))
  t601 = (0x20 * extract<7:0>(v9793))
  t602 = (0x21 * extract<7:0>(v9793))
  t603 = (0x22 * extract<7:0>(v9793))
  t604 = (0x23 * extract<7:0>(v9793))
  t605 = (0x24 * extract<7:0>(v9793))
  t606 = (0x25 * extract<7:0>(v9793))
  t607 = (0x26 * extract<7:0>(v9793))
  t608 = (0x27 * extract<7:0>(v9793))
  t609 = (0x28 * extract<7:0>(v9793))
  t610 = (0x29 * extract<7:0>(v9793))
  t611 = (0x2a * extract<7:0>(v9793))
  t612 = (0x2b * extract<7:0>(v9793))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180da95a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810858e2: mov rbp, rsp
    rbp = v2770;

    // 0x1810858ec: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1810858f5: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2247;

    // 0x181085907: mov rdx, rcx
    rdx = v2792;

    // 0x18108590a: and rdx, rax
    rdx = t1;

    // 0x18108590d: lea rsi, [rcx + 0xb0]
    rsi = t2;

    // 0x181085914: and rsi, rax
    rsi = t3;

    // 0x181085917: shr rcx, 0x29
    rcx = t4;

    // 0x18108591e: adc ecx, 0
    rcx = t5;

    // 0x181085921: shl rcx, 0x29
    rcx = t6;

    // 0x181085925: or rcx, rsi
    rcx = t7;

    // 0x181085928: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18108595c: mov rdx, r9
    rdx = v2900;

    // 0x18108595f: sub rdx, rcx
    rdx = t8;

    // 0x181085962: imul rdx, r10
    rdx = v2904;

    // 0x181085966: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18108596e: and rax, rbx
    rax = t9;

    // 0x181085978: mov rdi, r9
    rdi = v2900;

    // 0x18108597b: sub rdi, rbx
    rdi = t10;

    // 0x181085982: mov r9, r10
    r9 = v2898;

    // 0x18108598c: imul r9, rdi
    r9 = v2938;

    // 0x1810859c6: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1810859d1: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x1810859dd: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1810859e9: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1810859f2: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x181085a01: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181085a10: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181085a1c: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x181085a37: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181085a6e: sub rdi, r13
    rdi = t11;

    // 0x181085a7b: add rdx, rdi
    rdx = t12;

    // 0x181085a7e: imul rdx, r10
    rdx = v3216;

    // 0x181085a82: add r13, rbx
    r13 = t13;

    // 0x181085a8f: mov r11, rax
    r11 = v3158;

    // 0x181085a92: xor r11, r10
    r11 = v3236;

    // 0x181085a99: mov rcx, r11
    rcx = v3247;

    // 0x181085aa0: mov rdi, r11
    rdi = v3247;

    // 0x181085aaa: add r13, rdx
    r13 = t14;

    // 0x181085abe: mov r11, rax
    r11 = v3158;

    // 0x181085ac1: mov r10, rax
    r10 = v3158;

    // 0x181085ac4: xor r10, rdx
    r10 = v3295;

    // 0x181085acb: mov rcx, r10
    rcx = v3308;

    // 0x181085ad2: mov rax, r10
    rax = v3308;

    // 0x181085afd: mov rdi, r11
    rdi = v3297;

    // 0x181085b04: xor rdi, rdx
    rdi = v3364;

    // 0x181085b0b: mov rcx, rdi
    rcx = v3386;

    // 0x181085b12: mov r10, rdi
    r10 = v3386;

    // 0x181085b26: mov rdi, rax
    rdi = v3344;

    // 0x181085b79: mov rax, qword ptr [rbp - 0x10]
    rax = v3119;

    // 0x181085b97: or rdx, rbx
    rdx = v3357;

    // 0x181085bc0: xor r11, rbx
    r11 = v3579;

    // 0x181085bc7: mov rcx, r11
    rcx = v3588;

    // 0x181085bd5: mov r12, r11
    r12 = v3588;

    // 0x181085bdf: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2805;

    // 0x181085c16: imul rsi, rcx
    rsi = v3538;

    // 0x181085c21: mov r14, rax
    r14 = v3507;

    // 0x181085c3e: mov r9, rcx
    r9 = v3754;

    // 0x181085c41: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2898;

    // 0x181085c48: imul r9, r12
    r9 = v3762;

    // 0x181085c77: mov rax, rbx
    rax = v3817;

    // 0x181085c87: mov rdx, r8
    rdx = v2865;

    // 0x181085c8a: mov r15, qword ptr [rbp - 0x18]
    r15 = v3145;

    // 0x181085c8e: mov r8, r15
    r8 = v3832;

    // 0x181085cb1: imul r11, rax
    r11 = v3889;

    // 0x181085cd3: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3477;

    // 0x181085cf8: add r10, rcx
    r10 = v3975;

    // 0x181085d05: mov r9, rdx
    r9 = v3830;

    // 0x181085d0b: mov rdx, r15
    rdx = v3832;

    // 0x181085d2b: imul rsi, rax
    rsi = v4029;

    // 0x181085d4d: mov rbx, r9
    rbx = v4008;

    // 0x181085d5a: mov rdx, r9
    rdx = v4083;

    // 0x181085d60: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3509;

    // 0x181085d68: imul r10, qword ptr [rbp - 0x48]
    r10 = v4097;

    // 0x181085d6d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3717;

    // 0x181085d71: mov rsi, rdi
    rsi = v4103;

    // 0x181085d7d: mov r9, rsi
    r9 = v4123;

    // 0x181085d80: imul r9, r12
    r9 = v4131;

    // 0x181085d9a: imul rdx, rax
    rdx = v4153;

    // 0x181085da8: add rcx, rsi
    rcx = v4205;

    // 0x181085dbc: mov rsi, r15
    rsi = v3832;

    // 0x181085ddc: imul r9, rax
    r9 = v4257;

    // 0x181085e02: mov rcx, rdi
    rcx = v4103;

    // 0x181085e1e: imul rsi, r10
    rsi = v4332;

    // 0x181085e32: mov r14, qword ptr [rax + rdx]
    r14 = v3922;

    // 0x181085e5e: mov r13, r14
    r13 = v4373;

    // 0x181085e6b: mov r9, rdx
    r9 = v4388;

    // 0x181085e99: mov r11, rdx
    r11 = v4388;

    // 0x181085ee3: imul rcx, r10
    rcx = v4600;

    // 0x181085ef8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3717;

    // 0x181085f0c: imul r14, r10
    r14 = v4646;

    // 0x181085f21: mov rcx, qword ptr [rdi + rcx]
    rcx = v3922;

    // 0x181085f2c: mov r13, rcx
    r13 = v4676;

    // 0x181085f8c: imul r12, qword ptr [rbp - 0x50]
    r12 = v4854;

    // 0x181085f91: imul edi, dword ptr [rbp - 0x60], 0xb3351583
    rdi = t15;

    // 0x181085f9a: and esi, edi
    rsi = t16;

    // 0x181085f9c: lea ecx, [rax + rdi]
    rcx = t17;

    // 0x181085f9f: mov r9, rdi
    r9 = v4867;

    // 0x181085fa9: mov edi, ecx
    rdi = t17;

    // 0x181085fab: sub ecx, esi
    rcx = t18;

    // 0x181085fad: sub ecx, esi
    rcx = t19;

    // 0x181085fba: and edi, ebx
    rdi = t20;

    // 0x181085fbc: and ecx, ebx
    rcx = t21;

    // 0x181085fc1: mov ebx, r9d
    rbx = t15;

    // 0x181085fc4: shr ebx, 0x15
    rbx = t22;

    // 0x181085fc7: shr esi, 0x14
    rsi = t23;

    // 0x181085fcc: adc si, 0
    rsi = t24;

    // 0x181085fd3: adc bx, ax
    rbx = t25;

    // 0x181085fd6: sub ebx, esi
    rbx = t26;

    // 0x181085fd8: shl ebx, 0x15
    rbx = t27;

    // 0x181085fdb: or ebx, ecx
    rbx = t28;

    // 0x181085fdd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3119;

    // 0x181085ffc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4081;

    // 0x18108602c: mov r9, rdi
    r9 = v5080;

    // 0x18108602f: xor r9, rax
    r9 = v5084;

    // 0x181086036: mov rcx, r9
    rcx = v5095;

    // 0x18108603d: mov rsi, r9
    rsi = v5095;

    // 0x181086051: mov r15, rdi
    r15 = v5080;

    // 0x181086054: xor r15, r13
    r15 = v5124;

    // 0x18108605b: mov rcx, r15
    rcx = v5135;

    // 0x181086062: mov r8, r15
    r8 = v5135;

    // 0x181086087: mov r15, qword ptr [rbp - 0x30]
    r15 = v3509;

    // 0x18108609b: mov r9, qword ptr [rbp - 0x48]
    r9 = v3691;

    // 0x18108609f: imul r9, r15
    r9 = v5207;

    // 0x1810860a6: mov rdx, rsi
    rdx = v5171;

    // 0x1810860c8: mov rsi, rdi
    rsi = v5080;

    // 0x1810860d2: xor rsi, r14
    rsi = v5246;

    // 0x1810860d9: mov rcx, rsi
    rcx = v5268;

    // 0x1810860e0: mov r8, rsi
    r8 = v5268;

    // 0x1810860f8: mov r10, rdx
    r10 = v5228;

    // 0x18108610f: sete bl
    rbx = t29;

    // 0x18108611f: mov rsi, rdi
    rsi = v5080;

    // 0x181086122: xor rsi, rdx
    rsi = v5351;

    // 0x181086129: mov rcx, rsi
    rcx = v5362;

    // 0x181086130: mov rdi, rsi
    rdi = v5362;

    // 0x181086141: mov ecx, ebx
    rcx = t30;

    // 0x181086143: and cl, r13b
    rcx = t31;

    // 0x18108616d: mov r10, rcx
    r10 = v5442;

    // 0x181086177: add r11, r15
    r11 = v5207;

    // 0x181086184: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4081;

    // 0x181086192: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2898;

    // 0x1810861a3: sub rcx, r11
    rcx = v5515;

    // 0x1810861b3: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3819;

    // 0x1810861b7: imul rdx, rsi
    rdx = v5533;

    // 0x1810861bb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3717;

    // 0x1810861c5: sub rcx, r11
    rcx = v5557;

    // 0x1810861df: add rax, r11
    rax = v5599;

    // 0x1810861e5: mov r12, qword ptr [rbp - 0x78]
    r12 = v3918;

    // 0x1810861ed: add rax, rcx
    rax = v5615;

    // 0x1810861f0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2805;

    // 0x1810861f4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3145;

    // 0x1810861f8: sub rdx, rcx
    rdx = t32;

    // 0x1810861fb: imul rdx, rsi
    rdx = v5641;

    // 0x1810861ff: add rdx, rcx
    rdx = t33;

    // 0x18108621a: mov rsi, rdi
    rsi = v5476;

    // 0x181086220: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5030;

    // 0x181086237: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3691;

    // 0x18108623b: imul rcx, rdx
    rcx = v5697;

    // 0x181086250: mov rax, r15
    rax = v5715;

    // 0x181086259: imul rax, r8
    rax = v5725;

    // 0x18108627f: imul rcx, rdx
    rcx = v5783;

    // 0x181086283: mov rax, r15
    rax = v5715;

    // 0x18108628c: imul rax, r8
    rax = v5797;

    // 0x1810862b2: mov r9, rcx
    r9 = v5855;

    // 0x1810862ef: mov rax, rdx
    rax = v5705;

    // 0x1810862f2: imul r9, rdx
    r9 = v5863;

    // 0x1810862f6: mov rdx, r15
    rdx = v5715;

    // 0x1810862fc: mov rbx, rdx
    rbx = v5927;

    // 0x181086309: imul r13, rax
    r13 = v5884;

    // 0x18108630d: mov rdx, r15
    rdx = v5715;

    // 0x181086313: mov r9, rdx
    r9 = v5962;

    // 0x181086319: imul rcx, rax
    rcx = v5911;

    // 0x18108631d: mov rdx, rax
    rdx = v5919;

    // 0x181086361: mov rdi, rsi
    rdi = v5676;

    // 0x181086374: imul rax, rdx
    rax = v6041;

    // 0x181086389: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3509;

    // 0x181086393: add rdx, rsi
    rdx = v6106;

    // 0x181086396: mov r14, r8
    r14 = v5501;

    // 0x181086399: imul rbx, r8
    rbx = v5935;

    // 0x1810863a4: imul r9, r8
    r9 = v5970;

    // 0x1810863af: imul r15, r8
    r15 = v6005;

    // 0x1810863b9: mov r15, rdi
    r15 = v6058;

    // 0x1810863ce: imul rdx, r8
    rdx = v6114;

    // 0x1810863d7: mov r10, qword ptr [rbp - 0x28]
    r10 = v2792;

    // 0x1810863db: mov edi, r10d
    rdi = t34;

    // 0x1810863de: and edi, esi
    rdi = t35;

    // 0x1810863e0: lea r8d, [r10 + 0x58]
    r8 = t36;

    // 0x1810863e4: and r8d, esi
    r8 = t37;

    // 0x1810863e7: mov r9, r10
    r9 = v6201;

    // 0x1810863ea: shr r9, 0x18
    r9 = t38;

    // 0x1810863ee: mov ebx, r9d
    rbx = t39;

    // 0x1810863f1: and ebx, esi
    rbx = t40;

    // 0x1810863f6: adc r9d, 0
    r9 = t41;

    // 0x1810863fa: and esi, r9d
    rsi = t42;

    // 0x1810863fd: shl r9, 0x18
    r9 = t43;

    // 0x181086401: or r8, r9
    r8 = t44;

    // 0x181086404: shr r10, 0x30
    r10 = t45;

    // 0x18108640a: adc r10w, 0
    r10 = t46;

    // 0x181086419: and rsi, r8
    rsi = t47;

    // 0x18108641c: mov r8, rcx
    r8 = v6088;

    // 0x18108641f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3119;

    // 0x181086426: add r8, rsi
    r8 = t48;

    // 0x181086429: movzx esi, r10w
    rsi = t49;

    // 0x18108642d: shl rsi, 0x30
    rsi = t50;

    // 0x181086431: add r8, rsi
    r8 = t51;

    // 0x18108643b: sub r8, rax
    r8 = t52;

    // 0x181086444: sub r8, rdx
    r8 = t53;

    // 0x18108644d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3819;

    // 0x181086451: imul r8, rdi
    r8 = v6395;

    // 0x181086455: sub rcx, r8
    rcx = t54;

    // 0x181086458: add r11, r8
    r11 = t55;

    // 0x18108645f: add r11, rcx
    r11 = v6433;

    // 0x181086462: mov rax, qword ptr [rbp - 0x38]
    rax = v2805;

    // 0x181086466: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3457;

    // 0x18108646d: sub rax, rdx
    rax = t56;

    // 0x18108647a: add rax, rcx
    rax = t57;

    // 0x18108647d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3669;

    // 0x181086484: or rcx, qword ptr [rbp - 0xb8]
    rcx = v3553;

    // 0x181086491: mov r12, r14
    r12 = v6122;

    // 0x181086498: imul r14, rax
    r14 = v6467;

    // 0x1810864ac: sub rax, r14
    rax = t58;

    // 0x1810864b9: add rsi, rax
    rsi = t59;

    // 0x1810864bc: imul rsi, rdi
    rsi = v6528;

    // 0x1810864c0: add r14, qword ptr [rbp - 0xe0]
    r14 = t60;

    // 0x1810864d1: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3297;

    // 0x1810864d5: xor rdi, rax
    rdi = v6548;

    // 0x1810864dc: mov rcx, rdi
    rcx = v6559;

    // 0x1810864e3: mov rdx, rdi
    rdx = v6559;

    // 0x1810864ed: add r14, rsi
    r14 = t61;

    // 0x18108650f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4676;

    // 0x181086516: mov rdi, r9
    rdi = v6627;

    // 0x181086520: mov rcx, rdi
    rcx = v6638;

    // 0x181086527: mov r10, rdi
    r10 = v6638;

    // 0x18108653b: mov r8, r9
    r8 = v6627;

    // 0x181086545: mov rcx, r8
    rcx = v6678;

    // 0x18108654c: mov rbx, r8
    rbx = v6678;

    // 0x181086580: mov r15, r12
    r15 = v6493;

    // 0x18108658d: sub r8, rax
    r8 = v6765;

    // 0x181086598: imul r8, rcx
    r8 = v6777;

    // 0x1810865c1: mov rdi, r9
    rdi = v6627;

    // 0x1810865cb: mov rcx, rdi
    rcx = v6823;

    // 0x1810865d2: mov rbx, rdi
    rbx = v6823;

    // 0x1810865d9: shr rbx, cl
    rbx = v6838;

    // 0x18108660f: mov rcx, r9
    rcx = v6895;

    // 0x181086616: mov rdi, r9
    rdi = v6895;

    // 0x181086651: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5080;

    // 0x181086658: xor rdi, rsi
    rdi = v6974;

    // 0x18108665f: mov rcx, rdi
    rcx = v6985;

    // 0x181086666: mov rdx, rdi
    rdx = v6985;

    // 0x18108668e: add r8, rax
    r8 = v6785;

    // 0x181086691: mov rax, rdx
    rax = v7034;

    // 0x1810866b9: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3106;

    // 0x1810866c0: mov rdi, r10
    rdi = v7104;

    // 0x1810866c3: xor rdi, rsi
    rdi = t62;

    // 0x1810866c6: imul rdi, rsi
    rdi = t63;

    // 0x1810866ca: mov rcx, rdi
    rcx = v7115;

    // 0x1810866cd: shr rcx, 0x3c
    rcx = t64;

    // 0x1810866d1: mov rax, rdi
    rax = v7115;

    // 0x1810866d4: shr rax, 0x20
    rax = t65;

    // 0x1810866d8: shr rax, cl
    rax = t66;

    // 0x1810866db: add r12, r8
    r12 = v7052;

    // 0x1810866de: xor rax, rdi
    rax = t67;

    // 0x1810866e1: imul rax, rsi
    rax = t68;

    // 0x1810866ef: mov rdi, r10
    rdi = v7104;

    // 0x1810866f2: xor rdi, rsi
    rdi = t69;

    // 0x1810866f5: imul rdi, rsi
    rdi = t70;

    // 0x1810866f9: mov rcx, rdi
    rcx = v7174;

    // 0x1810866fc: shr rcx, 0x3c
    rcx = t71;

    // 0x181086700: mov r8, rdi
    r8 = v7174;

    // 0x181086703: shr r8, 0x20
    r8 = t72;

    // 0x181086707: shr r8, cl
    r8 = t73;

    // 0x18108670a: xor r8, rdi
    r8 = t74;

    // 0x18108670d: imul r8, rsi
    r8 = t75;

    // 0x181086711: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4081;

    // 0x181086715: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3819;

    // 0x18108672f: imul rsi, rcx
    rsi = v7227;

    // 0x181086737: xor r8, rax
    r8 = t76;

    // 0x181086749: sete sil
    rsi = t77;

    // 0x18108674d: mov ebx, esi
    rbx = t78;

    // 0x18108675f: mov rdi, r10
    rdi = v7104;

    // 0x181086762: xor rdi, rsi
    rdi = t79;

    // 0x181086765: imul rdi, rsi
    rdi = t80;

    // 0x181086769: mov rcx, rdi
    rcx = v7310;

    // 0x18108676c: shr rcx, 0x3c
    rcx = t81;

    // 0x181086770: mov r8, rdi
    r8 = v7310;

    // 0x181086773: shr r8, 0x20
    r8 = t82;

    // 0x181086777: shr r8, cl
    r8 = t83;

    // 0x18108677a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5937;

    // 0x181086781: mov r9, qword ptr [rbp - 0x138]
    r9 = v6124;

    // 0x18108678e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6139;

    // 0x18108679b: xor r8, rdi
    r8 = t84;

    // 0x18108679e: imul r8, rsi
    r8 = t85;

    // 0x1810867a2: xor r8, rax
    r8 = t86;

    // 0x1810867b2: sete r9b
    r9 = t87;

    // 0x1810867c7: mov rdi, r10
    rdi = v7104;

    // 0x1810867ca: xor rdi, rsi
    rdi = t88;

    // 0x1810867cd: imul rdi, rsi
    rdi = t89;

    // 0x1810867d1: mov rcx, rdi
    rcx = v7428;

    // 0x1810867d4: shr rcx, 0x3c
    rcx = t90;

    // 0x1810867d8: mov r8, rdi
    r8 = v7428;

    // 0x1810867db: shr r8, 0x20
    r8 = t91;

    // 0x1810867df: shr r8, cl
    r8 = t92;

    // 0x1810867e2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5986;

    // 0x1810867e6: mov r15, qword ptr [rbp - 0x80]
    r15 = v6154;

    // 0x1810867f6: xor r8, rdi
    r8 = t93;

    // 0x1810867f9: imul r8, rsi
    r8 = t94;

    // 0x1810867fd: and bl, r9b
    rbx = t95;

    // 0x181086800: and bl, dl
    rbx = t96;

    // 0x181086802: xor r8, rax
    r8 = t97;

    // 0x181086814: sete dl
    rdx = t98;

    // 0x181086817: mov r13d, edx
    r13 = t99;

    // 0x181086827: mov rdi, r10
    rdi = v7104;

    // 0x18108682a: xor rdi, rsi
    rdi = t100;

    // 0x18108682d: imul rdi, rsi
    rdi = t101;

    // 0x181086831: mov rcx, rdi
    rcx = v7540;

    // 0x181086834: shr rcx, 0x3c
    rcx = t102;

    // 0x181086838: mov rdx, rdi
    rdx = v7540;

    // 0x18108683b: shr rdx, 0x20
    rdx = t103;

    // 0x18108683f: shr rdx, cl
    rdx = t104;

    // 0x181086850: xor rdx, rdi
    rdx = t105;

    // 0x181086853: imul rdx, rsi
    rdx = t106;

    // 0x181086857: xor rdx, rax
    rdx = t107;

    // 0x181086861: mov rax, rdx
    rax = v7593;

    // 0x181086864: sub rax, r12
    rax = t108;

    // 0x181086867: mov r11, qword ptr [rbp - 0x28]
    r11 = v7248;

    // 0x18108686b: sub rax, r11
    rax = t109;

    // 0x181086878: mov r8, qword ptr [rbp - 0x60]
    r8 = v3080;

    // 0x18108687c: mov rdi, r8
    rdi = v7633;

    // 0x18108687f: xor rdi, rsi
    rdi = t110;

    // 0x181086882: imul rdi, rsi
    rdi = t111;

    // 0x181086886: mov rcx, rdi
    rcx = v7644;

    // 0x181086889: shr rcx, 0x3c
    rcx = t112;

    // 0x18108688d: mov rdx, rdi
    rdx = v7644;

    // 0x181086890: shr rdx, 0x20
    rdx = t113;

    // 0x181086894: shr rdx, cl
    rdx = t114;

    // 0x1810868a1: add r15, rax
    r15 = t115;

    // 0x1810868a4: xor rdx, rdi
    rdx = t116;

    // 0x1810868a7: imul rdx, rsi
    rdx = t117;

    // 0x1810868b5: mov rdi, r8
    rdi = v7633;

    // 0x1810868b8: mov rsi, r8
    rsi = v7633;

    // 0x1810868bb: xor rdi, rax
    rdi = t118;

    // 0x1810868be: imul rdi, rax
    rdi = t119;

    // 0x1810868c2: mov rcx, rdi
    rcx = v7707;

    // 0x1810868c5: shr rcx, 0x3c
    rcx = t120;

    // 0x1810868c9: mov r9, rdi
    r9 = v7707;

    // 0x1810868cc: shr r9, 0x20
    r9 = t121;

    // 0x1810868d0: shr r9, cl
    r9 = t122;

    // 0x1810868d3: xor r9, rdi
    r9 = t123;

    // 0x1810868d6: imul r9, rax
    r9 = t124;

    // 0x1810868da: xor rdx, r9
    rdx = t125;

    // 0x1810868e7: xor rax, rdx
    rax = t126;

    // 0x1810868f4: xor r8, rdi
    r8 = t127;

    // 0x1810868f7: imul r8, rdi
    r8 = t128;

    // 0x1810868fb: mov rcx, r8
    rcx = v7772;

    // 0x1810868fe: shr rcx, 0x3c
    rcx = t129;

    // 0x181086902: mov rdx, r8
    rdx = v7772;

    // 0x181086905: shr rdx, 0x20
    rdx = t130;

    // 0x181086909: shr rdx, cl
    rdx = t131;

    // 0x18108690c: xor rdx, r8
    rdx = t132;

    // 0x18108690f: imul rdx, rdi
    rdx = t133;

    // 0x181086913: xor rdx, r9
    rdx = t134;

    // 0x181086920: mov r8, rsi
    r8 = v7698;

    // 0x181086923: xor r8, rdi
    r8 = t135;

    // 0x181086926: imul r8, rdi
    r8 = t136;

    // 0x18108692a: mov rcx, r8
    rcx = v7830;

    // 0x18108692d: shr rcx, 0x3c
    rcx = t137;

    // 0x181086931: mov r10, r8
    r10 = v7830;

    // 0x181086934: shr r10, 0x20
    r10 = t138;

    // 0x181086938: shr r10, cl
    r10 = t139;

    // 0x181086945: xor rcx, rdx
    rcx = t140;

    // 0x181086948: or rcx, rax
    rcx = t141;

    // 0x18108694b: xor r10, r8
    r10 = t142;

    // 0x18108694e: imul r10, rdi
    r10 = t143;

    // 0x181086952: xor r10, r9
    r10 = t144;

    // 0x18108695f: xor rax, r10
    rax = t145;

    // 0x181086962: movzx edx, bl
    rdx = t146;

    // 0x181086965: and edx, r13d
    rdx = t147;

    // 0x18108696c: imul r15, rdx
    r15 = t148;

    // 0x181086970: mov r8, qword ptr [rbp - 0x40]
    r8 = v4081;

    // 0x18108697a: lea rbx, [r11 + r15]
    rbx = t149;

    // 0x18108697e: add rbx, r12
    rbx = t150;

    // 0x18108698b: sub rdi, rbx
    rdi = t151;

    // 0x18108699c: or rax, rcx
    rax = t152;

    // 0x18108699f: sete r14b
    r14 = t153;

    // 0x1810869a3: mov rcx, r8
    rcx = v7929;

    // 0x1810869b2: imul eax, dword ptr [rbp - 0x140]
    rax = t154;

    // 0x1810869bf: add ecx, eax
    rcx = t155;

    // 0x1810869c1: add ecx, 0x887591e4
    rcx = t156;

    // 0x1810869c7: ror ecx, 1
    rcx = t157;

    // 0x1810869d3: imul rax, rcx
    rax = t158;

    // 0x1810869e1: lea rdx, [rsi + r8]
    rdx = t159;

    // 0x1810869e5: imul rdx, qword ptr [rbp - 0x48]
    rdx = v8055;

    // 0x1810869ea: sub r8, rdx
    r8 = t160;

    // 0x1810869ed: add rax, r8
    rax = t161;

    // 0x1810869f0: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2918;

    // 0x1810869f7: add r11, r8
    r11 = t162;

    // 0x1810869fa: add r8, rsi
    r8 = t163;

    // 0x1810869fd: mov r10, rsi
    r10 = v7698;

    // 0x181086a0a: xor r10, rsi
    r10 = t164;

    // 0x181086a0d: imul r10, rsi
    r10 = t165;

    // 0x181086a11: mov rcx, r10
    rcx = v8106;

    // 0x181086a14: shr rcx, 0x3c
    rcx = t166;

    // 0x181086a18: mov r13, r10
    r13 = v8106;

    // 0x181086a1b: shr r13, 0x20
    r13 = t167;

    // 0x181086a1f: shr r13, cl
    r13 = t168;

    // 0x181086a22: xor r13, r10
    r13 = t169;

    // 0x181086a25: imul r13, rsi
    r13 = t170;

    // 0x181086a29: xor r13, r9
    r13 = t171;

    // 0x181086a33: mov rcx, r13
    rcx = v8146;

    // 0x181086a36: sub rcx, r12
    rcx = t172;

    // 0x181086a39: sub rcx, qword ptr [rbp - 0x28]
    rcx = t173;

    // 0x181086a3d: sub rcx, r15
    rcx = t174;

    // 0x181086a40: sub rcx, rdi
    rcx = v8182;

    // 0x181086a4d: add rsi, rcx
    rsi = t175;

    // 0x181086a50: add rbx, qword ptr [rbp - 0x100]
    rbx = t176;

    // 0x181086a57: add rbx, rdi
    rbx = v8208;

    // 0x181086a70: add rbx, r13
    rbx = t177;

    // 0x181086a73: add rbx, rsi
    rbx = v8248;

    // 0x181086a7a: mov r15, qword ptr [rbp - 0x40]
    r15 = v4081;

    // 0x181086a89: or rsi, qword ptr [rbp - 0x148]
    rsi = v3787;

    // 0x181086a99: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2805;

    // 0x181086a9d: shr rdi, cl
    rdi = t178;

    // 0x181086aa0: mov r10, qword ptr [rbp - 0x150]
    r10 = v3054;

    // 0x181086aa7: sub r10, rdi
    r10 = t179;

    // 0x181086aaa: mov rcx, r14
    rcx = v8224;

    // 0x181086aad: or rcx, qword ptr [rbp - 0x20]
    rcx = v7960;

    // 0x181086ab1: mov r9, qword ptr [rbp - 0x18]
    r9 = v7907;

    // 0x181086ab5: or rsi, r9
    rsi = v8342;

    // 0x181086ab8: or rsi, rcx
    rsi = v8344;

    // 0x181086abf: imul r10, rsi
    r10 = t180;

    // 0x181086ac3: add r10, rdi
    r10 = t181;

    // 0x181086ac6: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2673;

    // 0x181086ad4: mov r12, qword ptr [rbp - 0x10]
    r12 = v6745;

    // 0x181086ad8: imul rax, r12
    rax = v8069;

    // 0x181086ae9: add rdx, rax
    rdx = t182;

    // 0x181086aec: sub rdi, rdx
    rdi = t183;

    // 0x181086af9: add r10, rdi
    r10 = t184;

    // 0x181086afc: sub r11, rax
    r11 = t185;

    // 0x181086aff: sub r8, rax
    r8 = t186;

    // 0x181086b02: mov r14, qword ptr [rbp - 0x30]
    r14 = v7080;

    // 0x181086b0a: sub r11, r10
    r11 = v8446;

    // 0x181086b0d: sub r8, r10
    r8 = v8454;

    // 0x181086b10: add r10, rdx
    r10 = v8420;

    // 0x181086b13: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7235;

    // 0x181086b17: imul r11, rbx
    r11 = v8468;

    // 0x181086b1b: sub r8, r11
    r8 = t187;

    // 0x181086b1e: add r10, r11
    r10 = t188;

    // 0x181086b2b: add rdx, r10
    rdx = t189;

    // 0x181086b2e: mov rax, rcx
    rax = v8335;

    // 0x181086b31: or rax, r9
    rax = v8342;

    // 0x181086b34: imul r8, rax
    r8 = t190;

    // 0x181086b38: add rdx, r8
    rdx = t191;

    // 0x181086b3b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2673;

    // 0x181086b53: mov r9, r15
    r9 = v8275;

    // 0x181086b56: mov r8, qword ptr [rbp - 0x158]
    r8 = v3093;

    // 0x181086b5d: sub r8, rdx
    r8 = t192;

    // 0x181086b6a: add rdi, r8
    rdi = t193;

    // 0x181086b7a: imul rdi, rsi
    rdi = t194;

    // 0x181086b7e: add r8, rdi
    r8 = t195;

    // 0x181086b88: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3106;

    // 0x181086b8f: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3132;

    // 0x181086b96: sub rdi, rdx
    rdi = t196;

    // 0x181086b99: imul rdi, rsi
    rdi = t197;

    // 0x181086b9d: add rdi, rdx
    rdi = t198;

    // 0x181086ba7: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3297;

    // 0x181086bab: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3457;

    // 0x181086bc3: mov r15, qword ptr [rbp - 0x48]
    r15 = v3691;

    // 0x181086bc7: imul r8, r15
    r8 = v8671;

    // 0x181086bdb: imul rdx, r12
    rdx = v8689;

    // 0x181086be5: mov r10, rsi
    r10 = v8709;

    // 0x181086bfc: sub rdi, rsi
    rdi = v8733;

    // 0x181086c02: or rax, rbx
    rax = t199;

    // 0x181086c05: imul rdi, rax
    rdi = t200;

    // 0x181086c10: add r8, rdx
    r8 = v8697;

    // 0x181086c13: add r8, rsi
    r8 = v8776;

    // 0x181086c16: add r8, rdi
    r8 = t201;

    // 0x181086c19: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3173;

    // 0x181086c31: mov r10, qword ptr [rbp - 0x178]
    r10 = v3160;

    // 0x181086c70: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2898;

    // 0x181086c79: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3819;

    // 0x181086c84: mov ecx, dword ptr [rbp - 0x80]
    rcx = t202;

    // 0x181086c87: and cl, byte ptr [rbp - 0x88]
    rcx = t203;

    // 0x181086c8d: and cl, dil
    rcx = t204;

    // 0x181086c90: movzx edi, cl
    rdi = t205;

    // 0x181086c93: mov ecx, dword ptr [rbp - 0x90]
    rcx = t206;

    // 0x181086c99: and ecx, edi
    rcx = t207;

    // 0x181086ca2: or ecx, esi
    rcx = t208;

    // 0x181086ca4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8224;

    // 0x181086ca8: or ecx, ebx
    rcx = t208;

    // 0x181086caa: or eax, ecx
    rax = t208;

    // 0x181086cac: imul r10, rax
    r10 = t209;

    // 0x181086cb0: mul rdx
    rax = t210;
    rdx = t211;

    // 0x181086cb3: add rdx, r10
    rdx = t212;

    // 0x181086cb6: add rax, qword ptr [rbp - 0x108]
    rax = t213;

    // 0x181086cbd: adc rdx, qword ptr [rbp - 0x160]
    rdx = t214;

    // 0x181086cc4: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x181086cf4: imul rax, r15
    rax = v9043;

    // 0x181086d05: mov r11, qword ptr [rbp - 0x10]
    r11 = v6745;

    // 0x181086d09: imul rdx, r11
    rdx = v9057;

    // 0x181086d10: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7593;

    // 0x181086d17: sub rcx, rdx
    rcx = t215;

    // 0x181086d1a: mov r10, qword ptr [rbp - 0x100]
    r10 = v3041;

    // 0x181086d35: sub rcx, rax
    rcx = v9081;

    // 0x181086d42: add rsi, rcx
    rsi = t216;

    // 0x181086d52: mov r15, qword ptr [rbp - 0x18]
    r15 = v7907;

    // 0x181086d56: imul rsi, r15
    rsi = t217;

    // 0x181086d5d: sub rdi, rax
    rdi = v9146;

    // 0x181086d60: sub rdi, rsi
    rdi = t218;

    // 0x181086d6d: add r8, rdi
    r8 = t219;

    // 0x181086d70: add rax, rdx
    rax = v9091;

    // 0x181086d73: add rax, rsi
    rax = t220;

    // 0x181086d80: add rdx, rax
    rdx = t221;

    // 0x181086d83: mov r14, qword ptr [rbp - 0x38]
    r14 = v8335;

    // 0x181086d8b: add rdx, r8
    rdx = v9198;

    // 0x181086d9e: imul r13, r11
    r13 = v9233;

    // 0x181086da2: mov rax, qword ptr [rbp - 0x188]
    rax = v3067;

    // 0x181086dac: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7034;

    // 0x181086dc8: add rax, qword ptr [rbp - 0xc8]
    rax = t222;

    // 0x181086dcf: sub rax, rdx
    rax = v9279;

    // 0x181086ddc: add rsi, rax
    rsi = t223;

    // 0x181086de3: mov rax, rcx
    rax = v9255;

    // 0x181086de9: add rax, rdx
    rax = v9311;

    // 0x181086dec: mov rdx, rax
    rdx = v9319;

    // 0x181086dfc: add rax, rsi
    rax = v9331;

    // 0x181086e07: mov rsi, r11
    rsi = v9065;

    // 0x181086e14: imul rsi, rax
    rsi = v9360;

    // 0x181086e2a: sub rsi, rax
    rsi = v9362;

    // 0x181086e3a: imul rdx, qword ptr [rbp - 0x58]
    rdx = v9390;

    // 0x181086e42: mov r8, rsi
    r8 = v9402;

    // 0x181086e52: imul rsi, r15
    rsi = t224;

    // 0x181086e56: sub r8, rsi
    r8 = t225;

    // 0x181086e63: add rdi, r8
    rdi = t226;

    // 0x181086e6a: add r13, rax
    r13 = v9247;

    // 0x181086e70: add r13, rsi
    r13 = t227;

    // 0x181086e73: add r13, rdi
    r13 = v9464;

    // 0x181086e80: add rax, r13
    rax = t228;

    // 0x181086e83: add rax, qword ptr [rbp - 0x60]
    rax = t229;

    // 0x181086e8e: pop rbp
    rbp = v2057;

    // 0x1803b9c5f: mov rsp, r12
    rsp = v9006;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8373;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8537;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8603;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8638;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v8792;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t230;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18021ae03: mov rdi, r9
    rdi = v9552;

    // 0x18021ae06: mov rax, rcx
    rax = v9538;

    // 0x18021ae09: shl rdi, 0x19
    rdi = t231;

    // 0x18021ae0d: or rdi, rdx
    rdi = t232;

    // 0x18021ae1a: mov r9, rdi
    r9 = v9670;

    // 0x18021ae1d: imul r9, rdx
    r9 = t233;

    // 0x18021ae21: mov r14, r9
    r14 = v9681;

    // 0x18021ae24: shr r14, 0x20
    r14 = t234;

    // 0x18021ae28: mov rcx, r9
    rcx = v9681;

    // 0x18021ae2b: shr rcx, 0x3c
    rcx = t235;

    // 0x18021ae2f: shr r14, cl
    r14 = t236;

    // 0x18021ae32: mov rsi, r8
    rsi = v9530;

    // 0x18021ae35: xor r14, r9
    r14 = t237;

    // 0x18021ae38: imul r14, rdx
    r14 = t238;

    // 0x18021ae3c: xor r14, rdi
    r14 = t239;

    // 0x18021ae3f: shl rsi, 0x3a
    rsi = t240;

    // 0x18021ae43: or rsi, rax
    rsi = t241;

    // 0x18021ae46: mov r9, qword ptr [rsi + 0x270]
    r9 = 0x0;

    // 0x18021aec9: imul rax, r14
    rax = t242;

    // 0x18021aed7: xor rdi, rcx
    rdi = t243;

    // 0x18021aeda: xor rdi, rax
    rdi = t244;

    // 0x18021aee7: imul rax, r14
    rax = t245;

    // 0x18021aef5: xor rbx, rax
    rbx = t246;

    // 0x18021af02: imul rax, r14
    rax = t247;

    // 0x18021af0d: sub r8, rax
    r8 = t248;

    // 0x18021af10: mov rcx, rdi
    rcx = v9769;

    // 0x18021af13: mov rdx, rbx
    rdx = v9784;

    // 0x18021af16: call r8
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t249;
    *(uint8_t*)0x7fff001fee4e = t250;
    *(uint8_t*)0x7fff001fee4d = t251;
    *(uint8_t*)0x7fff001fee4c = t252;
    *(uint8_t*)0x7fff001fee4b = t253;
    *(uint8_t*)0x7fff001fee4a = t254;
    *(uint8_t*)0x7fff001fee49 = t255;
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
    *(uint8_t*)0x7fff001fee7f = t256;
    *(uint8_t*)0x7fff001fee7e = t257;
    *(uint8_t*)0x7fff001fee7d = t258;
    *(uint8_t*)0x7fff001fee7c = t259;
    *(uint8_t*)0x7fff001fee7b = t260;
    *(uint8_t*)0x7fff001fee7a = t261;
    *(uint8_t*)0x7fff001fee79 = t262;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t263;
    *(uint8_t*)0x7fff001fee26 = t264;
    *(uint8_t*)0x7fff001fee25 = t265;
    *(uint8_t*)0x7fff001fee24 = t266;
    *(uint8_t*)0x7fff001fee23 = t267;
    *(uint8_t*)0x7fff001fee22 = t268;
    *(uint8_t*)0x7fff001fee21 = t269;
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
    *(uint8_t*)0x7fff001feebf = t270;
    *(uint8_t*)0x7fff001feebe = t271;
    *(uint8_t*)0x7fff001feebd = t272;
    *(uint8_t*)0x7fff001feebc = t273;
    *(uint8_t*)0x7fff001feebb = t274;
    *(uint8_t*)0x7fff001feeba = t275;
    *(uint8_t*)0x7fff001feeb9 = t276;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t277;
    *(uint8_t*)0x7fff001feec6 = t278;
    *(uint8_t*)0x7fff001feec5 = t279;
    *(uint8_t*)0x7fff001feec4 = t280;
    *(uint8_t*)0x7fff001feec3 = t281;
    *(uint8_t*)0x7fff001feec2 = t282;
    *(uint8_t*)0x7fff001feec1 = t283;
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
    *(uint8_t*)0x7fff001feee7 = t284;
    *(uint8_t*)0x7fff001feee6 = t285;
    *(uint8_t*)0x7fff001feee5 = t286;
    *(uint8_t*)0x7fff001feee4 = t287;
    *(uint8_t*)0x7fff001feee3 = t288;
    *(uint8_t*)0x7fff001feee2 = t289;
    *(uint8_t*)0x7fff001feee1 = t290;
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
    *(uint8_t*)0x7fff001feeff = t291;
    *(uint8_t*)0x7fff001feefe = t292;
    *(uint8_t*)0x7fff001feefd = t293;
    *(uint8_t*)0x7fff001feefc = t294;
    *(uint8_t*)0x7fff001feefb = t295;
    *(uint8_t*)0x7fff001feefa = t296;
    *(uint8_t*)0x7fff001feef9 = t297;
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
    *(uint8_t*)0x7fff001fef0f = t298;
    *(uint8_t*)0x7fff001fef0e = t299;
    *(uint8_t*)0x7fff001fef0d = t300;
    *(uint8_t*)0x7fff001fef0c = t301;
    *(uint8_t*)0x7fff001fef0b = t302;
    *(uint8_t*)0x7fff001fef0a = t303;
    *(uint8_t*)0x7fff001fef09 = t304;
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
    *(uint8_t*)0x7fff001fef37 = t305;
    *(uint8_t*)0x7fff001fef36 = t306;
    *(uint8_t*)0x7fff001fef35 = t307;
    *(uint8_t*)0x7fff001fef34 = t308;
    *(uint8_t*)0x7fff001fef33 = t309;
    *(uint8_t*)0x7fff001fef32 = t310;
    *(uint8_t*)0x7fff001fef31 = t311;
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
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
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
    *(uint8_t*)0x7fff001fef7f = t319;
    *(uint8_t*)0x7fff001fef7e = t320;
    *(uint8_t*)0x7fff001fef7d = t321;
    *(uint8_t*)0x7fff001fef7c = t322;
    *(uint8_t*)0x7fff001fef7b = t323;
    *(uint8_t*)0x7fff001fef7a = t324;
    *(uint8_t*)0x7fff001fef79 = t325;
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
    *(uint8_t*)0x7fff001fefbf = t326;
    *(uint8_t*)0x7fff001fefbe = t327;
    *(uint8_t*)0x7fff001fefbd = t328;
    *(uint8_t*)0x7fff001fefbc = t329;
    *(uint8_t*)0x7fff001fefbb = t330;
    *(uint8_t*)0x7fff001fefba = t331;
    *(uint8_t*)0x7fff001fefb9 = t332;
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

    // 0x1804015ae: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180da95ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180da95cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810858e1: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810858f1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t333;
    *(uint8_t*)0x7fff001fee0e = t334;
    *(uint8_t*)0x7fff001fee0d = t335;
    *(uint8_t*)0x7fff001fee0c = t336;
    *(uint8_t*)0x7fff001fee0b = t337;
    *(uint8_t*)0x7fff001fee0a = t338;
    *(uint8_t*)0x7fff001fee09 = t339;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x18108591b: cmp rsi, rdx
    *(bytes<0>*)<sym> = t340;

    // 0x18108591e: adc ecx, 0
    *(bytes<0>*)<sym> = t341;

    // 0x18108593a: cmp r8, rax
    *(bytes<0>*)<sym> = 0x64e39e182dfab12d;

    // 0x18108594e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x64e39e182dfab12e;

    // 0x181085971: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t342;
    *(uint8_t*)0x7fff001fed6e = t343;
    *(uint8_t*)0x7fff001fed6d = t344;
    *(uint8_t*)0x7fff001fed6c = t345;
    *(uint8_t*)0x7fff001fed6b = t346;
    *(uint8_t*)0x7fff001fed6a = t347;
    *(uint8_t*)0x7fff001fed69 = t348;
    *(uint64_t*)0x7fff001fed68 = v2918;

    // 0x18108597e: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t349;
    *(uint8_t*)0x7fff001fedfe = t350;
    *(uint8_t*)0x7fff001fedfd = t351;
    *(uint8_t*)0x7fff001fedfc = t352;
    *(uint8_t*)0x7fff001fedfb = t353;
    *(uint8_t*)0x7fff001fedfa = t354;
    *(uint8_t*)0x7fff001fedf9 = t355;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x181085985: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2898;

    // 0x18108599d: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x98;
    *(uint8_t*)0x7fff001fecb6 = 0x6e;
    *(uint8_t*)0x7fff001fecb5 = 0xd6;
    *(uint8_t*)0x7fff001fecb4 = 0x4;
    *(uint8_t*)0x7fff001fecb3 = 0x2;
    *(uint8_t*)0x7fff001fecb2 = 0x5d;
    *(uint8_t*)0x7fff001fecb1 = 0x59;
    *(uint64_t*)0x7fff001fecb0 = v2976;

    // 0x1810859b4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x7e;
    *(uint8_t*)0x7fff001fed2e = 0x80;
    *(uint8_t*)0x7fff001fed2d = 0x99;
    *(uint8_t*)0x7fff001fed2c = 0xac;
    *(uint8_t*)0x7fff001fed2b = 0xd1;
    *(uint8_t*)0x7fff001fed2a = 0xdc;
    *(uint8_t*)0x7fff001fed29 = 0x9c;
    *(uint64_t*)0x7fff001fed28 = v3003;

    // 0x1810859bf: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3022;

    // 0x1810859ca: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xcf;
    *(uint8_t*)0x7fff001fed36 = 0xbd;
    *(uint8_t*)0x7fff001fed35 = 0xc2;
    *(uint8_t*)0x7fff001fed34 = 0x4b;
    *(uint8_t*)0x7fff001fed33 = 0xc0;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xc4;
    *(uint64_t*)0x7fff001fed30 = v3041;

    // 0x1810859d6: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t356;
    *(uint8_t*)0x7fff001fece6 = t357;
    *(uint8_t*)0x7fff001fece5 = t358;
    *(uint8_t*)0x7fff001fece4 = t359;
    *(uint8_t*)0x7fff001fece3 = t360;
    *(uint8_t*)0x7fff001fece2 = t361;
    *(uint8_t*)0x7fff001fece1 = t362;
    *(uint64_t*)0x7fff001fece0 = v3054;

    // 0x1810859e2: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v3067;

    // 0x1810859ee: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t363;
    *(uint8_t*)0x7fff001fedd6 = t364;
    *(uint8_t*)0x7fff001fedd5 = t365;
    *(uint8_t*)0x7fff001fedd4 = t366;
    *(uint8_t*)0x7fff001fedd3 = t367;
    *(uint8_t*)0x7fff001fedd2 = t368;
    *(uint8_t*)0x7fff001fedd1 = t369;
    *(uint64_t*)0x7fff001fedd0 = v3080;

    // 0x1810859fa: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t370;
    *(uint8_t*)0x7fff001fecde = t371;
    *(uint8_t*)0x7fff001fecdd = t372;
    *(uint8_t*)0x7fff001fecdc = t373;
    *(uint8_t*)0x7fff001fecdb = t374;
    *(uint8_t*)0x7fff001fecda = t375;
    *(uint8_t*)0x7fff001fecd9 = t376;
    *(uint64_t*)0x7fff001fecd8 = v3093;

    // 0x181085a09: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t377;
    *(uint8_t*)0x7fff001fed3e = t378;
    *(uint8_t*)0x7fff001fed3d = t379;
    *(uint8_t*)0x7fff001fed3c = t380;
    *(uint8_t*)0x7fff001fed3b = t381;
    *(uint8_t*)0x7fff001fed3a = t382;
    *(uint8_t*)0x7fff001fed39 = t383;
    *(uint64_t*)0x7fff001fed38 = v3106;

    // 0x181085a18: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3119;

    // 0x181085a24: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t384;
    *(uint8_t*)0x7fff001fecce = t385;
    *(uint8_t*)0x7fff001feccd = t386;
    *(uint8_t*)0x7fff001feccc = t387;
    *(uint8_t*)0x7fff001feccb = t388;
    *(uint8_t*)0x7fff001fecca = t389;
    *(uint8_t*)0x7fff001fecc9 = t390;
    *(uint64_t*)0x7fff001fecc8 = v3132;

    // 0x181085a33: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3145;

    // 0x181085a47: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3160;

    // 0x181085a56: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3173;

    // 0x181085a5d: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fed10 = v3158;

    // 0x181085b00: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3297;

    // 0x181085b29: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3344;

    // 0x181085b4a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd7;
    *(uint8_t*)0x7fff001fed46 = 0x2f;
    *(uint8_t*)0x7fff001fed45 = 0xa;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x19;
    *(uint8_t*)0x7fff001fed42 = 0x91;
    *(uint8_t*)0x7fff001fed41 = 0xa0;
    *(uint64_t*)0x7fff001fed40 = v3457;

    // 0x181085b5e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x80;
    *(uint8_t*)0x7fff001fed56 = 0x7f;
    *(uint8_t*)0x7fff001fed55 = 0x2a;
    *(uint8_t*)0x7fff001fed54 = 0x52;
    *(uint8_t*)0x7fff001fed53 = 0xee;
    *(uint8_t*)0x7fff001fed52 = 0x45;
    *(uint8_t*)0x7fff001fed51 = 0x5c;
    *(uint64_t*)0x7fff001fed50 = v3477;

    // 0x181085b80: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3509;

    // 0x181085b9a: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3553;

    // 0x181085bce: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x181085c00: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3669;

    // 0x181085c12: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3691;

    // 0x181085c27: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3717;

    // 0x181085c58: cmp r8, r11
    *(bytes<0>*)<sym> = 0xf756eac3eadc72f;

    // 0x181085c5e: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3787;

    // 0x181085c71: cmp r8, r11
    *(bytes<0>*)<sym> = 0xf756eac3eadc730;

    // 0x181085c94: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3836;

    // 0x181085cc2: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0xfca785daea3d9b7a;

    // 0x181085cda: mov qword ptr [rbx + r13], rdi
    *(uint64_t*)0x7fff001fed10 = v3922;

    // 0x181085cf4: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3918;

    // 0x181085d3c: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x60000000040f = 0x0;
    *(uint8_t*)0x60000000040e = 0x0;
    *(uint8_t*)0x60000000040d = 0x60;
    *(uint8_t*)0x60000000040c = 0x0;
    *(uint8_t*)0x60000000040b = 0x0;
    *(uint8_t*)0x60000000040a = 0x0;
    *(uint8_t*)0x600000000409 = 0x4;
    *(uint64_t*)0x600000000408 = v4051;

    // 0x181085db5: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0xc0;
    *(uint8_t*)0x7fff001fedf6 = 0x32;
    *(uint8_t*)0x7fff001fedf5 = 0xa5;
    *(uint8_t*)0x7fff001fedf4 = 0xd0;
    *(uint8_t*)0x7fff001fedf3 = 0xa3;
    *(uint8_t*)0x7fff001fedf2 = 0x5c;
    *(uint8_t*)0x7fff001fedf1 = 0xbd;
    *(uint64_t*)0x7fff001fedf0 = v4081;

    // 0x181085de0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3819;

    // 0x181085df1: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x0;
    *(uint8_t*)0x600000000405 = 0x60;
    *(uint8_t*)0x600000000404 = 0x0;
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x0;
    *(uint8_t*)0x600000000401 = 0x4;
    *(uint64_t*)0x600000000400 = v4290;

    // 0x181085e7b: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181085ea6: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181085eaf: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181085edf: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4349;

    // 0x181085f2f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x80;
    *(uint8_t*)0x7fff001fed96 = 0x7f;
    *(uint8_t*)0x7fff001fed95 = 0x2a;
    *(uint8_t*)0x7fff001fed94 = 0x52;
    *(uint8_t*)0x7fff001fed93 = 0xee;
    *(uint8_t*)0x7fff001fed92 = 0x45;
    *(uint8_t*)0x7fff001fed91 = 0x5c;
    *(uint64_t*)0x7fff001fed90 = v4676;

    // 0x181085f3d: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xfffaa36e;

    // 0x181085f5d: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xffd6b447;

    // 0x181085f66: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x294bb9;

    // 0x181085f91: imul edi, dword ptr [rbp - 0x60], 0xb3351583
    *(bytes<0>*)<sym> = t391;

    // 0x181085f9a: and esi, edi
    *(bytes<0>*)<sym> = t392;

    // 0x181085f9c: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t393;

    // 0x181085fa2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t394;
    *(uint8_t*)0x7fff001fecf6 = t395;
    *(uint8_t*)0x7fff001fecf5 = t396;
    *(uint8_t*)0x7fff001fecf4 = t397;
    *(uint8_t*)0x7fff001fecf3 = t398;
    *(uint8_t*)0x7fff001fecf2 = t399;
    *(uint8_t*)0x7fff001fecf1 = t400;
    *(uint64_t*)0x7fff001fecf0 = v4867;

    // 0x181085fab: sub ecx, esi
    *(bytes<0>*)<sym> = t401;

    // 0x181085fad: sub ecx, esi
    *(bytes<0>*)<sym> = t402;

    // 0x181085fba: and edi, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x181085fbc: and ecx, ebx
    *(bytes<0>*)<sym> = t404;

    // 0x181085fc4: shr ebx, 0x15
    *(bytes<0>*)<sym> = t405;

    // 0x181085fc7: shr esi, 0x14
    *(bytes<0>*)<sym> = t406;

    // 0x181085fca: cmp edi, ecx
    *(bytes<0>*)<sym> = t407;

    // 0x181085fd0: cmp edi, r8d
    *(bytes<0>*)<sym> = t408;

    // 0x181085fd6: sub ebx, esi
    *(bytes<0>*)<sym> = t409;

    // 0x181085fd8: shl ebx, 0x15
    *(bytes<0>*)<sym> = t410;

    // 0x181085fdb: or ebx, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x181085feb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3;
    *(uint64_t*)0x7fff001fed88 = v5030;

    // 0x1810860b3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe95074c5679f4cb0;

    // 0x1810860ba: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1810860cb: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5080;

    // 0x1810860ea: mov dword ptr [r12 + r10], ebx
    *(uint8_t*)0x7fff001fed13 = t412;
    *(uint8_t*)0x7fff001fed12 = t413;
    *(uint8_t*)0x7fff001fed11 = t414;
    *(uint32_t*)0x7fff001fed10 = v5018;

    // 0x1810860fb: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x38;
    *(uint8_t*)0x7fff001feda6 = 0x66;
    *(uint8_t*)0x7fff001feda5 = 0x4b;
    *(uint8_t*)0x7fff001feda4 = 0xe0;
    *(uint64_t*)0x7fff001feda0 = v5228;

    // 0x18108610c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa94b84fb7dca84a7;

    // 0x181086141: mov ecx, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x181086153: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x25f9ca109844cc66;

    // 0x18108615e: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x181086170: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5442;

    // 0x18108620c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x600000000417 = t416;
    *(uint8_t*)0x600000000416 = t417;
    *(uint8_t*)0x600000000415 = t418;
    *(uint8_t*)0x600000000414 = t419;
    *(uint8_t*)0x600000000413 = t420;
    *(uint8_t*)0x600000000412 = t421;
    *(uint8_t*)0x600000000411 = t422;
    *(uint64_t*)0x600000000410 = v5653;

    // 0x181086302: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x81;
    *(uint8_t*)0x7fff001fedae = 0x81;
    *(uint8_t*)0x7fff001fedad = 0x69;
    *(uint8_t*)0x7fff001fedac = 0xaf;
    *(uint8_t*)0x7fff001fedab = 0xed;
    *(uint8_t*)0x7fff001fedaa = 0x4a;
    *(uint8_t*)0x7fff001feda9 = 0x94;
    *(uint64_t*)0x7fff001feda8 = v5937;

    // 0x181086323: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v5986;

    // 0x18108639d: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x7e;
    *(uint8_t*)0x7fff001fecfe = 0x7f;
    *(uint8_t*)0x7fff001fecfd = 0x16;
    *(uint8_t*)0x7fff001fecfc = 0x4f;
    *(uint8_t*)0x7fff001fecfb = 0x12;
    *(uint8_t*)0x7fff001fecfa = 0xd5;
    *(uint8_t*)0x7fff001fecf9 = 0x58;
    *(uint64_t*)0x7fff001fecf8 = v6124;

    // 0x1810863a8: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x81;
    *(uint8_t*)0x7fff001fed06 = 0x7f;
    *(uint8_t*)0x7fff001fed05 = 0xda;
    *(uint8_t*)0x7fff001fed04 = 0x2f;
    *(uint8_t*)0x7fff001fed03 = 0x2e;
    *(uint8_t*)0x7fff001fed02 = 0xbb;
    *(uint8_t*)0x7fff001fed01 = 0xa0;
    *(uint64_t*)0x7fff001fed00 = v6139;

    // 0x1810863b3: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x7f;
    *(uint8_t*)0x7fff001fedb6 = 0x80;
    *(uint8_t*)0x7fff001fedb5 = 0x16;
    *(uint8_t*)0x7fff001fedb4 = 0x4e;
    *(uint64_t*)0x7fff001fedb0 = v6154;

    // 0x1810863c8: mov dword ptr [rbp - 0xe4], ebx
    *(uint8_t*)0x7fff001fed4f = 0x5c;
    *(uint8_t*)0x7fff001fed4e = 0xa3;
    *(uint8_t*)0x7fff001fed4d = 0x24;
    *(uint8_t*)0x7fff001fed4c = 0xe;
    *(uint32_t*)0x7fff001fed4c = 0x5ca3240e;

    // 0x1810863db: mov edi, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x1810863de: and edi, esi
    *(bytes<0>*)<sym> = t424;

    // 0x1810863e0: lea r8d, [r10 + 0x58]
    *(bytes<0>*)<sym> = t425;

    // 0x1810863e4: and r8d, esi
    *(bytes<0>*)<sym> = t426;

    // 0x1810863ee: mov ebx, r9d
    *(bytes<0>*)<sym> = t427;

    // 0x1810863f1: and ebx, esi
    *(bytes<0>*)<sym> = t428;

    // 0x1810863f3: cmp r8d, edi
    *(bytes<0>*)<sym> = t429;

    // 0x1810863f6: adc r9d, 0
    *(bytes<0>*)<sym> = t430;

    // 0x1810863fa: and esi, r9d
    *(bytes<0>*)<sym> = t431;

    // 0x181086408: cmp esi, ebx
    *(bytes<0>*)<sym> = t432;

    // 0x181086429: movzx esi, r10w
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x1810864fe: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x90;
    *(uint8_t*)0x7fff001fed7e = 0x2f;
    *(uint8_t*)0x7fff001fed7d = 0x89;
    *(uint8_t*)0x7fff001fed7c = 0x80;
    *(uint8_t*)0x7fff001fed7b = 0x90;
    *(uint8_t*)0x7fff001fed7a = 0xc9;
    *(uint8_t*)0x7fff001fed79 = 0xf4;
    *(uint64_t*)0x7fff001fed78 = v6607;

    // 0x18108657c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6745;

    // 0x1810865a9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x46ff83808abfb16b;

    // 0x1810865f0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x472eac8fdafd6c3d;

    // 0x181086639: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2e30648a912e075e;

    // 0x181086687: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x68;
    *(uint8_t*)0x7fff001fed76 = 0x69;
    *(uint8_t*)0x7fff001fed75 = 0x3;
    *(uint8_t*)0x7fff001fed74 = 0x60;
    *(uint8_t*)0x7fff001fed73 = 0x53;
    *(uint8_t*)0x7fff001fed72 = 0x11;
    *(uint8_t*)0x7fff001fed71 = 0x98;
    *(uint64_t*)0x7fff001fed70 = v7034;

    // 0x1810866a7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7080;

    // 0x18108672b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7235;

    // 0x181086733: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7248;

    // 0x181086746: cmp r8, rcx
    *(bytes<0>*)<sym> = t435;

    // 0x18108674d: mov ebx, esi
    *(bytes<0>*)<sym> = t436;

    // 0x18108674f: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = t436;

    // 0x181086795: movdqu xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x7e;
    *(uint8_t*)0x7fff001fed16 = 0x80;
    *(uint8_t*)0x7fff001fed15 = 0x99;
    *(uint8_t*)0x7fff001fed14 = 0xac;
    *(uint8_t*)0x7fff001fed13 = 0xd1;
    *(uint8_t*)0x7fff001fed12 = 0xdc;
    *(uint128_t*)0x7fff001fed10 = 0x7e8099acd1dc9c72;

    // 0x1810867af: cmp r8, rcx
    *(bytes<0>*)<sym> = t437;

    // 0x1810867f1: mov word ptr [r15 + rcx], r13w
    *(uint8_t*)0x7fff001fed11 = 0x24;
    *(uint16_t*)0x7fff001fed10 = 0x240e;

    // 0x181086811: cmp r8, rcx
    *(bytes<0>*)<sym> = t438;

    // 0x181086817: mov r13d, edx
    *(bytes<0>*)<sym> = t439;

    // 0x18108681a: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t439;

    // 0x18108684c: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x5f = t440;
    *(uint8_t*)0x5e = t441;
    *(uint8_t*)0x5d = t442;
    *(uint8_t*)0x5c = t443;
    *(uint8_t*)0x5b = t444;
    *(uint8_t*)0x5a = t445;
    *(uint8_t*)0x59 = t446;
    *(uint64_t*)0x58 = v6588;

    // 0x18108685a: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t447;
    *(uint8_t*)0x7fff001fed9e = t448;
    *(uint8_t*)0x7fff001fed9d = t449;
    *(uint8_t*)0x7fff001fed9c = t450;
    *(uint8_t*)0x7fff001fed9b = t451;
    *(uint8_t*)0x7fff001fed9a = t452;
    *(uint8_t*)0x7fff001fed99 = t453;
    *(uint64_t*)0x7fff001fed98 = v7593;

    // 0x181086962: movzx edx, bl
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x181086965: and edx, r13d
    *(bytes<0>*)<sym> = t456;

    // 0x181086968: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t457;
    *(uint8_t*)0x7fff001fee1e = t458;
    *(uint8_t*)0x7fff001fee1d = t459;
    *(uint8_t*)0x7fff001fee1c = t460;
    *(uint8_t*)0x7fff001fee1b = t461;
    *(uint8_t*)0x7fff001fee1a = t462;
    *(uint8_t*)0x7fff001fee19 = t463;
    *(uint64_t*)0x7fff001fee18 = v7907;

    // 0x181086991: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7960;

    // 0x1810869b2: imul eax, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t464;

    // 0x1810869bf: add ecx, eax
    *(bytes<0>*)<sym> = t465;

    // 0x1810869c1: add ecx, 0x887591e4
    *(bytes<0>*)<sym> = t466;

    // 0x181086a2c: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t467;
    *(uint8_t*)0x7fff001fed6e = t468;
    *(uint8_t*)0x7fff001fed6d = t469;
    *(uint8_t*)0x7fff001fed6c = t470;
    *(uint8_t*)0x7fff001fed6b = t471;
    *(uint8_t*)0x7fff001fed6a = t472;
    *(uint8_t*)0x7fff001fed69 = t473;
    *(uint64_t*)0x7fff001fed68 = v8146;

    // 0x181086a62: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8224;

    // 0x181086a76: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t474;
    *(uint8_t*)0x7fff001fedd6 = t475;
    *(uint8_t*)0x7fff001fedd5 = t476;
    *(uint8_t*)0x7fff001fedd4 = t477;
    *(uint8_t*)0x7fff001fedd3 = t478;
    *(uint8_t*)0x7fff001fedd2 = t479;
    *(uint8_t*)0x7fff001fedd1 = t480;
    *(uint64_t*)0x7fff001fedd0 = v8256;

    // 0x181086abb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8335;

    // 0x181086acd: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t474;
    *(uint8_t*)0x7fff001fee46 = t475;
    *(uint8_t*)0x7fff001fee45 = t476;
    *(uint8_t*)0x7fff001fee44 = t477;
    *(uint8_t*)0x7fff001fee43 = t478;
    *(uint8_t*)0x7fff001fee42 = t479;
    *(uint8_t*)0x7fff001fee41 = t480;
    *(uint64_t*)0x7fff001fee40 = v8256;

    // 0x181086ad0: mov qword ptr [rdi + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t481;
    *(uint8_t*)0x7fff001fee7e = t482;
    *(uint8_t*)0x7fff001fee7d = t483;
    *(uint8_t*)0x7fff001fee7c = t484;
    *(uint8_t*)0x7fff001fee7b = t485;
    *(uint8_t*)0x7fff001fee7a = t486;
    *(uint8_t*)0x7fff001fee79 = t487;
    *(uint64_t*)0x7fff001fee78 = v8373;

    // 0x181086b42: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t488;
    *(uint8_t*)0x7fff001feebe = t489;
    *(uint8_t*)0x7fff001feebd = t490;
    *(uint8_t*)0x7fff001feebc = t491;
    *(uint8_t*)0x7fff001feebb = t492;
    *(uint8_t*)0x7fff001feeba = t493;
    *(uint8_t*)0x7fff001feeb9 = t494;
    *(uint64_t*)0x7fff001feeb8 = v8537;

    // 0x181086b81: mov qword ptr [rcx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t495;
    *(uint8_t*)0x7fff001feec6 = t496;
    *(uint8_t*)0x7fff001feec5 = t497;
    *(uint8_t*)0x7fff001feec4 = t498;
    *(uint8_t*)0x7fff001feec3 = t499;
    *(uint8_t*)0x7fff001feec2 = t500;
    *(uint8_t*)0x7fff001feec1 = t501;
    *(uint64_t*)0x7fff001feec0 = v8603;

    // 0x181086ba0: mov qword ptr [rcx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t502;
    *(uint8_t*)0x7fff001fef0e = t503;
    *(uint8_t*)0x7fff001fef0d = t504;
    *(uint8_t*)0x7fff001fef0c = t505;
    *(uint8_t*)0x7fff001fef0b = t506;
    *(uint8_t*)0x7fff001fef0a = t507;
    *(uint8_t*)0x7fff001fef09 = t508;
    *(uint64_t*)0x7fff001fef08 = v8638;

    // 0x181086c84: mov ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t439;

    // 0x181086c90: movzx edi, cl
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x181086c93: mov ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t436;

    // 0x181086c99: and ecx, edi
    *(bytes<0>*)<sym> = t511;

    // 0x181086ca2: or ecx, esi
    *(bytes<0>*)<sym> = t512;

    // 0x181086ccb: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t513;
    *(uint8_t*)0x7fff001fefb6 = t514;
    *(uint8_t*)0x7fff001fefb5 = t515;
    *(uint8_t*)0x7fff001fefb4 = t516;
    *(uint8_t*)0x7fff001fefb3 = t517;
    *(uint8_t*)0x7fff001fefb2 = t518;
    *(uint8_t*)0x7fff001fefb1 = t519;
    *(uint64_t*)0x7fff001fefb0 = v8792;

    // 0x181086cd3: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t520;
    *(uint8_t*)0x7fff001fefce = t521;
    *(uint8_t*)0x7fff001fefcd = t522;
    *(uint8_t*)0x7fff001fefcc = t523;
    *(uint8_t*)0x7fff001fefcb = t524;
    *(uint8_t*)0x7fff001fefca = t525;
    *(uint8_t*)0x7fff001fefc9 = t526;
    *(uint64_t*)0x7fff001fefc8 = v8998;

    // 0x181086cdb: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t527;
    *(uint8_t*)0x7fff001fefc6 = t528;
    *(uint8_t*)0x7fff001fefc5 = t529;
    *(uint8_t*)0x7fff001fefc4 = t530;
    *(uint8_t*)0x7fff001fefc3 = t531;
    *(uint8_t*)0x7fff001fefc2 = t532;
    *(uint8_t*)0x7fff001fefc1 = t533;
    *(uint64_t*)0x7fff001fefc0 = v8990;

    // 0x181086d8e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t534;
    *(uint8_t*)0x7fff001fefde = t535;
    *(uint8_t*)0x7fff001fefdd = t536;
    *(uint8_t*)0x7fff001fefdc = t537;
    *(uint8_t*)0x7fff001fefdb = t538;
    *(uint8_t*)0x7fff001fefda = t539;
    *(uint8_t*)0x7fff001fefd9 = t540;
    *(uint64_t*)0x7fff001fefd8 = v9212;

    // 0x181086dff: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9339;

    // 0x1803b9c62: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x1803b9c67;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t541;

    // 0x1803b9c6f: call 0x18021adfa
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x1803b9c74;

    // 0x18021adfa: push r14
    *(uint8_t*)0x7fff001feff7 = t542;
    *(uint8_t*)0x7fff001feff6 = t543;
    *(uint8_t*)0x7fff001feff5 = t544;
    *(uint8_t*)0x7fff001feff4 = t545;
    *(uint8_t*)0x7fff001feff3 = t546;
    *(uint8_t*)0x7fff001feff2 = t547;
    *(uint8_t*)0x7fff001feff1 = t548;
    *(uint64_t*)0x7fff001feff0 = v9550;

    // 0x18021adfc: push rsi
    *(uint8_t*)0x7fff001fefef = t549;
    *(uint8_t*)0x7fff001fefee = t550;
    *(uint8_t*)0x7fff001fefed = t551;
    *(uint8_t*)0x7fff001fefec = t552;
    *(uint8_t*)0x7fff001fefeb = t553;
    *(uint8_t*)0x7fff001fefea = t554;
    *(uint8_t*)0x7fff001fefe9 = t555;
    *(uint64_t*)0x7fff001fefe8 = v9566;

    // 0x18021adfd: push rdi
    *(uint8_t*)0x7fff001fefe7 = t556;
    *(uint8_t*)0x7fff001fefe6 = t557;
    *(uint8_t*)0x7fff001fefe5 = t558;
    *(uint8_t*)0x7fff001fefe4 = t559;
    *(uint8_t*)0x7fff001fefe3 = t560;
    *(uint8_t*)0x7fff001fefe2 = t561;
    *(uint8_t*)0x7fff001fefe1 = t562;
    *(uint64_t*)0x7fff001fefe0 = v9524;

    // 0x18021adfe: push rbx
    *(uint8_t*)0x7fff001fefdf = t563;
    *(uint8_t*)0x7fff001fefde = t564;
    *(uint8_t*)0x7fff001fefdd = t565;
    *(uint8_t*)0x7fff001fefdc = t566;
    *(uint8_t*)0x7fff001fefdb = t567;
    *(uint8_t*)0x7fff001fefda = t568;
    *(uint8_t*)0x7fff001fefd9 = t569;
    *(uint64_t*)0x7fff001fefd8 = v9558;

    // 0x18021ae4d: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x18021af16: call r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x21;
    *(uint8_t*)0x7fff001fefa9 = 0xaf;
    *(uint64_t*)0x7fff001fefa8 = 0x18021af19;

    // 0x401980e1b0441bfc: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t570;
    *(uint8_t*)0x415880015a79ed90 = t570;

    // 0x401980e1b0441bfe: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t571;
    *(uint8_t*)0x415880015a79ed90 = t571;

    // 0x401980e1b0441c00: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t572;
    *(uint8_t*)0x415880015a79ed90 = t572;

    // 0x401980e1b0441c02: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t573;
    *(uint8_t*)0x415880015a79ed90 = t573;

    // 0x401980e1b0441c04: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t574;
    *(uint8_t*)0x415880015a79ed90 = t574;

    // 0x401980e1b0441c06: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t575;
    *(uint8_t*)0x415880015a79ed90 = t575;

    // 0x401980e1b0441c08: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t576;
    *(uint8_t*)0x415880015a79ed90 = t576;

    // 0x401980e1b0441c0a: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t577;
    *(uint8_t*)0x415880015a79ed90 = t577;

    // 0x401980e1b0441c0c: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t578;
    *(uint8_t*)0x415880015a79ed90 = t578;

    // 0x401980e1b0441c0e: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t579;
    *(uint8_t*)0x415880015a79ed90 = t579;

    // 0x401980e1b0441c10: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t580;
    *(uint8_t*)0x415880015a79ed90 = t580;

    // 0x401980e1b0441c12: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t581;
    *(uint8_t*)0x415880015a79ed90 = t581;

    // 0x401980e1b0441c14: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t582;
    *(uint8_t*)0x415880015a79ed90 = t582;

    // 0x401980e1b0441c16: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t583;
    *(uint8_t*)0x415880015a79ed90 = t583;

    // 0x401980e1b0441c18: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t584;
    *(uint8_t*)0x415880015a79ed90 = t584;

    // 0x401980e1b0441c1a: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t585;
    *(uint8_t*)0x415880015a79ed90 = t585;

    // 0x401980e1b0441c1c: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t586;
    *(uint8_t*)0x415880015a79ed90 = t586;

    // 0x401980e1b0441c1e: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t587;
    *(uint8_t*)0x415880015a79ed90 = t587;

    // 0x401980e1b0441c20: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t588;
    *(uint8_t*)0x415880015a79ed90 = t588;

    // 0x401980e1b0441c22: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t589;
    *(uint8_t*)0x415880015a79ed90 = t589;

    // 0x401980e1b0441c24: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t590;
    *(uint8_t*)0x415880015a79ed90 = t590;

    // 0x401980e1b0441c26: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t591;
    *(uint8_t*)0x415880015a79ed90 = t591;

    // 0x401980e1b0441c28: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t592;
    *(uint8_t*)0x415880015a79ed90 = t592;

    // 0x401980e1b0441c2a: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t593;
    *(uint8_t*)0x415880015a79ed90 = t593;

    // 0x401980e1b0441c2c: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t594;
    *(uint8_t*)0x415880015a79ed90 = t594;

    // 0x401980e1b0441c2e: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t595;
    *(uint8_t*)0x415880015a79ed90 = t595;

    // 0x401980e1b0441c30: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t596;
    *(uint8_t*)0x415880015a79ed90 = t596;

    // 0x401980e1b0441c32: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t597;
    *(uint8_t*)0x415880015a79ed90 = t597;

    // 0x401980e1b0441c34: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t598;
    *(uint8_t*)0x415880015a79ed90 = t598;

    // 0x401980e1b0441c36: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t599;
    *(uint8_t*)0x415880015a79ed90 = t599;

    // 0x401980e1b0441c38: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t600;
    *(uint8_t*)0x415880015a79ed90 = t600;

    // 0x401980e1b0441c3a: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t601;
    *(uint8_t*)0x415880015a79ed90 = t601;

    // 0x401980e1b0441c3c: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t602;
    *(uint8_t*)0x415880015a79ed90 = t602;

    // 0x401980e1b0441c3e: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t603;
    *(uint8_t*)0x415880015a79ed90 = t603;

    // 0x401980e1b0441c40: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t604;
    *(uint8_t*)0x415880015a79ed90 = t604;

    // 0x401980e1b0441c42: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t605;
    *(uint8_t*)0x415880015a79ed90 = t605;

    // 0x401980e1b0441c44: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t606;
    *(uint8_t*)0x415880015a79ed90 = t606;

    // 0x401980e1b0441c46: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t607;
    *(uint8_t*)0x415880015a79ed90 = t607;

    // 0x401980e1b0441c48: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t608;
    *(uint8_t*)0x415880015a79ed90 = t608;

    // 0x401980e1b0441c4a: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t609;
    *(uint8_t*)0x415880015a79ed90 = t609;

    // 0x401980e1b0441c4c: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t610;
    *(uint8_t*)0x415880015a79ed90 = t610;

    // 0x401980e1b0441c4e: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t611;
    *(uint8_t*)0x415880015a79ed90 = t611;

    // 0x401980e1b0441c50: add byte ptr [rax], al
    *(uint8_t*)0x415880015a79ed90 = t612;
    *(uint8_t*)0x415880015a79ed90 = t612;
```
