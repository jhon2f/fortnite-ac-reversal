# Devirtualized pseudocode — chain bdll_1803b13d5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b13d5` |
| seed | `0xd12d4695bd0e9ca9` |
| insns_emulated | `1615` |
| expected_insns | `1373` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1443 |
| raw mem_writes | 1732 |
| stmts after lifting | 3175 |
| constant-only writes before fold | 1319 |
| constant-only writes after fold  | 1319 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 928 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x4
   r13 = 0xffffffff00000000
   rsp = 0x7fff001feee0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2863)
    t2 = zext<?>(v2866)
    t3 = zext<?>(v2874)
    t4 = zext<?>(v2877)
    t5 = (v2885 >> 0x16)
    t6 = zext<?>(v2894)
    t7 = zext<?>(v2897)
    t8 = zext<?>(v2913)
    t9 = zext<?>(v2922)
   t10 = (v2914 << 0x16)
   t11 = (v2878 | v2930)
   t12 = (v2944 >> 0x2c)
   t13 = zext<?>(v2961)
   t14 = (v2962 << 0x2c)
   t15 = (v2977 & v2937)
   t16 = (v2979 | v2970)
   t17 = concat(extract<63:8>(v2970), 0x1)
   t18 = (v3055 - v2986)
   t19 = (v3304 ^ v3302)
   t20 = (v3306 * v3302)
   t21 = (v3317 >> 0x3c)
   t22 = (v3326 >> 0x20)
   t23 = (v3328 >> (zext<64>(extract<7:0>(v3319)) & 0x3f))
   t24 = (v3335 ^ v3313)
   t25 = (v3361 * v3302)
   t26 = (v3374 ^ v3372)
   t27 = (v3376 * v3372)
   t28 = (v3387 >> 0x3c)
   t29 = (v3396 >> 0x20)
   t30 = (v3398 >> (zext<64>(extract<7:0>(v3389)) & 0x3f))
   t31 = (v3405 ^ v3383)
   t32 = (v3412 * v3372)
   t33 = (v3368 ^ v3419)
   t34 = (v3430 + v3423)
   t35 = (v3442 ^ v3440)
   t36 = (v3444 * v3440)
   t37 = (v3455 >> 0x3c)
   t38 = (v3464 >> 0x20)
   t39 = (v3466 >> (zext<64>(extract<7:0>(v3457)) & 0x3f))
   t40 = (v3473 ^ v3451)
   t41 = (v3480 * v3440)
   t42 = (v3487 ^ v3419)
   t43 = (v3500 ^ v3498)
   t44 = (v3502 * v3498)
   t45 = (v3513 >> 0x3c)
   t46 = (v3522 >> 0x20)
   t47 = (v3524 >> (zext<64>(extract<7:0>(v3515)) & 0x3f))
   t48 = (v3538 ^ v3491)
   t49 = (v3531 ^ v3509)
   t50 = (v3547 * v3498)
   t51 = (v3554 ^ v3419)
   t52 = (v3565 ^ v3558)
   t53 = (v3567 | v3540)
   t54 = concat(0x0, ((v3586 == 1) ? 0x1 : 0x0))
   t55 = (v3095 ^ v3590)
   t56 = (v3592 * v3590)
   t57 = (v3603 >> 0x3c)
   t58 = (v3612 >> 0x20)
   t59 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
   t60 = (v3621 ^ v3599)
   t61 = (v3628 * v3590)
   t62 = (v3635 ^ v3419)
   t63 = concat(0x0, ((v3661 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v3709)
   t65 = (v3710 * v3432)
   t66 = (v3912 - v3717)
   t67 = (v3922 + v3717)
   t68 = (v4141 - v4133)
   t69 = (v4151 + v4143)
   t70 = (v4384 - v4173)
   t71 = (v4586 - v4394)
   t72 = (v4588 - v4409)
   t73 = (v4617 + v4609)
   t74 = (v4665 ^ v4663)
   t75 = (v4667 * v4663)
   t76 = (v4678 >> 0x3c)
   t77 = (v4687 >> 0x20)
   t78 = (v4689 >> (zext<64>(extract<7:0>(v4680)) & 0x3f))
   t79 = (v4696 ^ v4674)
   t80 = (v4712 ^ v4710)
   t81 = (v4714 * v4710)
   t82 = (v4725 >> 0x3c)
   t83 = (v4734 >> 0x20)
   t84 = (v4736 >> (zext<64>(extract<7:0>(v4727)) & 0x3f))
   t85 = (v4703 * v4663)
   t86 = (v4743 ^ v4721)
   t87 = (v4754 * v4710)
   t88 = (v4761 ^ v4750)
   t89 = (v4774 ^ v4772)
   t90 = (v4776 * v4772)
   t91 = (v4787 >> 0x3c)
   t92 = (v4796 >> 0x20)
   t93 = (v4798 >> (zext<64>(extract<7:0>(v4789)) & 0x3f))
   t94 = (v4812 ^ v4765)
   t95 = (v4805 ^ v4783)
   t96 = (v4821 * v4772)
   t97 = (v4828 ^ v4750)
   t98 = (v4839 ^ v4832)
   t99 = (v4841 | v4814)
  t100 = (v4857 ^ v4855)
  t101 = (v4859 * v4855)
  t102 = (v4870 >> 0x3c)
  t103 = (v4879 >> 0x20)
  t104 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
  t105 = (v4888 ^ v4866)
  t106 = (v4895 * v4855)
  t107 = (v4902 ^ v4750)
  t108 = (v4913 ^ v4906)
  t109 = (v4931 + v4596)
  t110 = (v4941 - v4933)
  t111 = (v4915 | v4848)
  t112 = concat(0x0, ((v4980 == 1) ? 0x1 : 0x0))
  t113 = (v2818 ^ v4984)
  t114 = (v4986 * v4984)
  t115 = (v4997 >> 0x3c)
  t116 = (v5006 >> 0x20)
  t117 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
  t118 = (v5015 ^ v4993)
  t119 = (v5046 * v4984)
  t120 = (v5053 ^ v4750)
  t121 = (v5064 - v4394)
  t122 = (v5066 - v4409)
  t123 = (v5098 + v5090)
  t124 = (v4933 + v2805)
  t125 = (v5124 + v5116)
  t126 = (v5181 - v5183)
  t127 = (v5185 + v5172)
  t128 = (v5201 + v5193)
  t129 = (v5219 - v5183)
  t130 = (v5223 - v5213)
  t131 = (v5239 + v5231)
  t132 = (v5183 + v5255)
  t133 = -(v5255)
  t134 = (v5315 + v5263)
  t135 = (v5338 - v5331)
  t136 = (v5348 + v5340)
  t137 = concat(extract<63:8>(v5319), 0x1)
  t138 = concat(extract<63:8>(v5319), 0x0)
  t139 = (v5423 + v5454)
  t140 = (v5477 - v5391)
  t141 = (v5487 + v5391)
  t142 = (v5510 - v5512)
  t143 = (v5538 + v5512)
  t144 = (v5675 - v5673)
  t145 = (v5677 + v5666)
  t146 = (v5685 - v5693)
  t147 = (v5703 + v5695)
  t148 = (v5713 + v5693)
  t149 = (v5725 - v5717)
  t150 = (v5057 - v5717)
  t151 = (v5755 + v5747)
  t152 = (v5717 + v5673)
  t153 = (v5785 + v5777)
  t154 = (v6021 + v5149)
  t155 = (v6095 + v6093)
  t156 = (v6116 + v6093)
  t157 = (v6097 + v2234)
  t158 = (v6145 + v6137)
  t159 = concat(0x0, (((~(v6192) & ~(v6196)) == 1) ? 0x1 : 0x0))
  t160 = (v6228 * v6213)
  t161 = zext<?>(v6236)
  t162 = zext<?>(v6239)
  t163 = zext<?>(v6260)
  t164 = (v6268 >> 0x11)
  t165 = zext<?>(v6277)
  t166 = (v6296 << 0x15)
  t167 = (v6298 | v6261)
  t168 = zext<?>(v6312)
  t169 = (v6230 >> 0x22)
  t170 = zext<?>(v6327)
  t171 = zext<?>(v6348)
  t172 = zext<?>(v6356)
  t173 = zext<?>(v6364)
  t174 = (v6383 << 0x15)
  t175 = (v6385 | v6357)
  t176 = (v6399 & v6305)
  t177 = (v6412 & v6410)
  t178 = concat(0x0, (((~(v6430) & ~(v6434)) == 1) ? 0x1 : 0x0))
  t179 = (v6436 + v6392)
  t180 = zext<?>(v6440)
  t181 = (v6441 << 0x22)
  t182 = (v6449 | v6401)
  t183 = (v6463 >> 0x23)
  t184 = (v6438 >> 0x1)
  t185 = zext<?>(v6479)
  t186 = (v6488 & v6456)
  t187 = (v6456 + v6408)
  t188 = (v6499 & v6410)
  t189 = (v6408 + v6456)
  t190 = (v6510 + 0x8)
  t191 = (v6512 & v6501)
  t192 = concat(0x0, (((~(v6536) & ~(v6540)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6552)
  t194 = (v6553 << 0x23)
  t195 = (v6520 - v6568)
  t196 = (v6570 + v6561)
  t197 = (v6586 ^ v6179)
  t198 = (v6595 ^ v6179)
  t199 = (v6597 - v6588)
  t200 = (v6612 + v6604)
  t201 = (v6578 * v6200)
  t202 = (v6676 - v6653)
  t203 = (v6697 + v6678)
  t204 = (v6753 - v6766)
  t205 = concat(0x0, (((~(v6816) & ~(v6820)) == 1) ? 0x1 : 0x0))
  t206 = (v6848 - v6766)
  t207 = (v6456 + v6497)
  t208 = (v6890 + 0x10)
  t209 = (v6898 & v6906)
  t210 = concat(0x0, (((~(v6924) & ~(v6928)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6940)
  t212 = (v6941 << 0x23)
  t213 = (v6908 - v6882)
  t214 = (v6968 ^ v6966)
  t215 = (v6972 * v6966)
  t216 = (v6983 >> 0x3c)
  t217 = (v6992 >> 0x20)
  t218 = (v6994 >> (zext<64>(extract<7:0>(v6985)) & 0x3f))
  t219 = (v6956 + v6949)
  t220 = (v7001 ^ v6979)
  t221 = (v7016 * v6966)
  t222 = (v7031 ^ v7029)
  t223 = (v7033 * v7029)
  t224 = (v7044 >> 0x3c)
  t225 = (v7053 >> 0x20)
  t226 = (v7055 >> (zext<64>(extract<7:0>(v7046)) & 0x3f))
  t227 = (v7062 ^ v7040)
  t228 = (v7078 ^ v7076)
  t229 = (v7080 * v7076)
  t230 = (v7091 >> 0x3c)
  t231 = (v7100 >> 0x20)
  t232 = (v7102 >> (zext<64>(extract<7:0>(v7093)) & 0x3f))
  t233 = (v7069 * v7029)
  t234 = (v7109 ^ v7087)
  t235 = (v7120 * v7076)
  t236 = (v7127 ^ v7116)
  t237 = (v7140 ^ v7138)
  t238 = (v7142 * v7138)
  t239 = (v7153 >> 0x3c)
  t240 = (v7162 >> 0x20)
  t241 = (v7164 >> (zext<64>(extract<7:0>(v7155)) & 0x3f))
  t242 = (v7178 ^ v7131)
  t243 = (v7171 ^ v7149)
  t244 = (v7187 * v7138)
  t245 = (v7194 ^ v7116)
  t246 = (v7205 ^ v7198)
  t247 = (v7008 * v6198)
  t248 = (v7027 ^ v7116)
  t249 = (v7280 + v7260)
  t250 = (v7207 | v7180)
  t251 = concat(0x0, ((v7308 == 1) ? 0x1 : 0x0))
  t252 = (v7314 ^ v7312)
  t253 = (v7316 * v7312)
  t254 = (v7327 >> 0x3c)
  t255 = (v7336 >> 0x20)
  t256 = (v7338 >> (zext<64>(extract<7:0>(v7329)) & 0x3f))
  t257 = (v7345 ^ v7323)
  t258 = (v7352 * v7312)
  t259 = (v7359 ^ v7116)
  t260 = concat(0x0, ((v7385 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v7563)
  t262 = (v7288 * v7571)
  t263 = zext<?>(v7748)
  t264 = concat(extract<63:8>(v7749), ((((~(v6816) & ~(v6820)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7751)))
  t265 = -(v7731)
  t266 = (v7768 + v7760)
  t267 = zext<?>(v7779)
  t268 = (v7770 * v7780)
  t269 = (v7969 + v7760)
  t270 = (v7976 - v7793)
  t271 = (v8003 + v7995)
  t272 = concat(0x0, (0x2 & (((~(v6816) & ~(v6820)) == 1) ? 0x1 : 0x0)))
  t273 = (v8026 - v7793)
  t274 = zext<?>(v8045)
  t275 = (v8059 + v8036)
  t276 = (v8061 * v8046)
  t277 = (v8036 - v8069)
  t278 = (v8085 ^ v8081)
  t279 = (v8087 * v8081)
  t280 = (v8098 >> 0x3c)
  t281 = (v8107 >> 0x20)
  t282 = (v8109 >> (zext<64>(extract<7:0>(v8100)) & 0x3f))
  t283 = (v8123 + v8073)
  t284 = (v8116 ^ v8094)
  t285 = (v8133 * v8081)
  t286 = (v8146 ^ v8144)
  t287 = (v8148 * v8144)
  t288 = (v8159 >> 0x3c)
  t289 = (v8168 >> 0x20)
  t290 = (v8170 >> (zext<64>(extract<7:0>(v8161)) & 0x3f))
  t291 = (v8177 ^ v8155)
  t292 = (v8184 * v8144)
  t293 = (v8140 ^ v8191)
  t294 = (v8204 ^ v8202)
  t295 = (v8206 * v8202)
  t296 = (v8217 >> 0x3c)
  t297 = (v8226 >> 0x20)
  t298 = (v8228 >> (zext<64>(extract<7:0>(v8219)) & 0x3f))
  t299 = (v8242 ^ v8195)
  t300 = (v8235 ^ v8213)
  t301 = (v8251 * v8202)
  t302 = (v8258 ^ v8191)
  t303 = (v8269 ^ v8262)
  t304 = (v8271 | v8244)
  t305 = (v8287 ^ v8285)
  t306 = (v8289 * v8285)
  t307 = (v8300 >> 0x3c)
  t308 = (v8309 >> 0x20)
  t309 = (v8311 >> (zext<64>(extract<7:0>(v8302)) & 0x3f))
  t310 = (v8318 ^ v8296)
  t311 = (v8325 * v8285)
  t312 = (v8332 ^ v8191)
  t313 = (v8343 ^ v8336)
  t314 = zext<?>(v8354)
  t315 = concat(extract<63:8>(v8355), ((((~(v6192) & ~(v6196)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7751)))
  t316 = zext<?>(v8365)
  t317 = (v8125 * v8366)
  t318 = (v8345 | v8278)
  t319 = concat(0x0, ((v8388 == 1) ? 0x1 : 0x0))
  t320 = zext<?>(v8394)
  t321 = (v8415 - v8083)
  t322 = (v8417 ^ v8441)
  t323 = (v8443 * v8441)
  t324 = (v8454 >> 0x3c)
  t325 = (v8463 >> 0x20)
  t326 = (v8465 >> (zext<64>(extract<7:0>(v8456)) & 0x3f))
  t327 = (v8479 * v8413)
  t328 = (v8487 | v8366)
  t329 = (v8481 * v8489)
  t330 = (v8496 + v8413)
  t331 = (v8472 ^ v8450)
  t332 = (v8519 * v8526)
  t333 = (v8528 ^ v8191)
  t334 = (v7760 + v8532)
  t335 = (v8550 - v8558)
  t336 = (v8560 - v8069)
  t337 = (v8576 - v8368)
  t338 = (v8592 + v8584)
  t339 = (v8604 + v7731)
  t340 = (v8612 + v8558)
  t341 = (v8628 + v8069)
  t342 = (v8636 + v8368)
  t343 = (v8652 + v8644)
  t344 = (v8594 * v8485)
  t345 = (v8654 + v8662)
  t346 = (v8685 ^ v8687)
  t347 = (v8696 - v8689)
  t348 = (v8706 + v8698)
  t349 = (v8716 ^ v8687)
  t350 = (v8725 ^ v8687)
  t351 = (v8734 ^ v8687)
  t352 = concat(extract<63:8>(v8687), ~(extract<7:0>(v8687)))
  t353 = concat(extract<63:8>(v8687), (~(extract<7:0>(v8687)) | ((v6795 == 1) ? 0x1 : 0x0)))
  t354 = zext<?>(v8764)
  t355 = zext<?>(v8767)
  t356 = (v8756 | v8775)
  t357 = (v8708 * v8786)
  t358 = (v8718 - v8689)
  t359 = (v8797 - v8793)
  t360 = (v8813 + v8805)
  t361 = (v8793 + v8689)
  t362 = (v8831 + v8823)
  t363 = (v8815 * v8489)
  t364 = (v8833 + v8841)
  t365 = (v8879 - v8433)
  t366 = (v8775 | v8754)
  t367 = (v8881 * v8889)
  t368 = (v8902 - v8433)
  t369 = (v8727 - v8433)
  t370 = (v8433 + v8896)
  t371 = (v8904 - v8896)
  t372 = (v8912 - v8896)
  t373 = (v8928 * v8946)
  t374 = (v8920 + v8953)
  t375 = (v8936 - v8953)
  t376 = (v8973 + v8965)
  t377 = (v8975 * v8489)
  t378 = (v8983 + v8957)
  t379 = (v8889 * v6699)
  t380 = (v8736 - v9010)
  t381 = (v9012 - v9006)
  t382 = (v9028 + v9020)
  t383 = (v9042 - v9006)
  t384 = (v9006 + v9010)
  t385 = (v9030 * v8946)
  t386 = (v9050 - v9066)
  t387 = (v9058 + v9066)
  t388 = (v9086 + v9078)
  t389 = (v9070 * v8489)
  t390 = (v9088 + v9096)
  t391 = (v9119 * v9121)
  t392 = (v9123 * v8489)
  t393 = (v9127 + v9121)
  t394 = (v9150 * v9152)
  t395 = (v9154 * v8489)
  t396 = (v9158 + v9152)
  t397 = zext<?>(v9181)
  t398 = (v9184 - v9182)
  t399 = (v9186 * v8786)
  t400 = -(v9182)
  t401 = (v9182 + v9194)
  t402 = (v9200 - v9194)
  t403 = (v9216 * v8489)
  t404 = (v9224 + v9208)
  t405 = (v9251 * v8489)
  t406 = (v9255 + v9249)
  t407 = zext<?>(v9291)
  t408 = (v9292 | v8946)
  t409 = zext<?>(v9326)
  t410 = zext<?>(v9336)
  t411 = zext<?>(v9341)
  t412 = zext<?>(v9349)
  t413 = zext<?>(v9359)
  t414 = (v9324 << 0x12)
  t415 = (v9368 | v9360)
  t416 = (v9384 & v9375)
  t417 = zext<?>(v9401)
  t418 = (v9402 << 0x22)
  t419 = (v9417 + v9410)
  t420 = (v9433 * v8489)
  t421 = (v9474 * v9472)
  t422 = (v9476 * v8489)
  t423 = (v9480 + v9472)
  t424 = (v9503 + v9505)
  t425 = (v9507 * v9515)
  t426 = (v9521 - v9517)
  t427 = (v9531 + v9517)
  t428 = (v9523 * v9541)
  t429 = (v9533 + v9543)
  t430 = (v9568 - v9566)
  t431 = (v9578 + v9570)
  t432 = (v9566 + v9505)
  t433 = (v9598 + v9596)
  t434 = (v9580 * v9541)
  t435 = (v9600 + v9608)
  t436 = (v9641 * v7564)
  t437 = -(v9643)
  t438 = (v9655 + v9647)
  t439 = (v9657 * v9515)
  t440 = (v9647 - v9665)
  t441 = (v9677 + v9669)
  t442 = (v9699 + v9691)
  t443 = (v9701 * v8046)
  t444 = (v9691 - v9709)
  t445 = (v9721 + v9713)
  t446 = (v9723 * v8366)
  t447 = (v9713 - v9731)
  t448 = (v9735 + v9639)
  t449 = (v9743 * v9541)
  t450 = (v9643 + v6734)
  t451 = (v9755 + v9665)
  t452 = (v9771 + v9709)
  t453 = (v9779 + v9731)
  t454 = (v9787 + v9751)
  t455 = (v9803 + v9795)
  t456 = (v9805 + v8666)
  t457 = zext<?>(v10029)
  t458 = (v10036 * v10034)
  t459 = (v10042 >> 0x20)
  t460 = (v10051 >> 0x3c)
  t461 = (v10044 >> (zext<64>(extract<7:0>(v10053)) & 0x3f))
  t462 = (v10060 ^ v10038)
  t463 = (v10069 * v10034)
  t464 = (v10076 ^ v9863)
  t465 = (v10094 * v10080)
  t466 = (v10100 ^ v10096)
  t467 = (v10109 * v10080)
  t468 = (v10115 ^ v10111)
  t469 = (v10124 * v10080)
  t470 = (v10130 ^ v10126)
  t471 = (v10139 * v10080)
  t472 = zext<?>(v10152)
  t473 = (v10102 ^ v10153)
  t474 = (v10155 * v10117)
  t475 = (v10174 ^ v10166)
  t476 = zext<?>(v10192)
  t477 = (v10162 ^ v10193)
  t478 = (v10195 * v10117)
  t479 = (v10166 + v10132)
  t480 = (v10214 ^ v10206)
  t481 = zext<?>(v10232)
  t482 = (v10202 ^ v10233)
  t483 = (v10235 * v10117)
  t484 = (v10206 + v10132)
  t485 = (v10254 ^ v10246)
  t486 = zext<?>(v10272)
  t487 = (v10242 ^ v10273)
  t488 = (v10275 * v10117)
  t489 = (v10246 + v10132)
  t490 = (v10294 ^ v10286)
  t491 = (v10141 ^ v10067)
  t492 = zext<?>(v10328)
  t493 = (v10371 * v10080)
  t494 = (v10377 ^ v9863)
  t495 = (v10390 ^ v10373)
  t496 = (v10404 * v10080)
  t497 = (v10410 ^ v10406)
  t498 = (v10419 * v10080)
  t499 = (v10425 - v10421)
  t500 = (v10533 * v10531)
  t501 = (v10539 >> 0x20)
  t502 = (v10548 >> 0x3c)
  t503 = (v10541 >> (zext<64>(extract<7:0>(v10550)) & 0x3f))
  t504 = (v10557 ^ v10535)
  t505 = (v10564 * v10531)
  t506 = (v10571 ^ v10529)
  t507 = (v10582 * v10575)
  t508 = -(v10584)
  t509 = (v10600 * v10575)
  t510 = -(v10602)
  t511 = (v10618 * v10575)
  t512 = -(v10620)
  t513 = (v10636 * v10575)
  t514 = -(v10638)
  t515 = (v10654 * v10575)
  t516 = (v10660 ^ v10529)
  t517 = (v10662 ^ v10656)
  t518 = (v10676 * v10575)
  t519 = (v10682 - v10678)
  t520 = (v10746 * v10744)
  t521 = (v10752 >> 0x20)
  t522 = (v10761 >> 0x3c)
  t523 = (v10754 >> (zext<64>(extract<7:0>(v10763)) & 0x3f))
  t524 = (v10770 ^ v10748)
  t525 = (v10777 * v10744)
  t526 = (v10784 ^ v10669)
  t527 = (v10795 * v10788)
  t528 = (v10801 ^ v10797)
  t529 = (v10810 * v10788)
  t530 = (v10816 ^ v10812)
  t531 = (v10825 * v10788)
  t532 = (v10831 ^ v10827)
  t533 = extract<63:56>(v2059)
  t534 = extract<55:48>(v2059)
  t535 = extract<47:40>(v2059)
  t536 = extract<39:32>(v2059)
  t537 = extract<31:24>(v2059)
  t538 = extract<23:16>(v2059)
  t539 = extract<15:8>(v2059)
  t540 = extract<63:56>(v2050)
  t541 = extract<55:48>(v2050)
  t542 = extract<47:40>(v2050)
  t543 = extract<39:32>(v2050)
  t544 = extract<31:24>(v2050)
  t545 = extract<23:16>(v2050)
  t546 = extract<15:8>(v2050)
  t547 = extract<63:56>(v2056)
  t548 = extract<55:48>(v2056)
  t549 = extract<47:40>(v2056)
  t550 = extract<39:32>(v2056)
  t551 = extract<31:24>(v2056)
  t552 = extract<23:16>(v2056)
  t553 = extract<15:8>(v2056)
  t554 = extract<63:56>(v2048)
  t555 = extract<55:48>(v2048)
  t556 = extract<47:40>(v2048)
  t557 = extract<39:32>(v2048)
  t558 = extract<31:24>(v2048)
  t559 = extract<23:16>(v2048)
  t560 = extract<15:8>(v2048)
  t561 = extract<63:56>(v2049)
  t562 = extract<55:48>(v2049)
  t563 = extract<47:40>(v2049)
  t564 = extract<39:32>(v2049)
  t565 = extract<31:24>(v2049)
  t566 = extract<23:16>(v2049)
  t567 = extract<15:8>(v2049)
  t568 = extract<63:56>(v2055)
  t569 = extract<55:48>(v2055)
  t570 = extract<47:40>(v2055)
  t571 = extract<39:32>(v2055)
  t572 = extract<31:24>(v2055)
  t573 = extract<23:16>(v2055)
  t574 = extract<15:8>(v2055)
  t575 = extract<63:56>(v2054)
  t576 = extract<55:48>(v2054)
  t577 = extract<47:40>(v2054)
  t578 = extract<39:32>(v2054)
  t579 = extract<31:24>(v2054)
  t580 = extract<23:16>(v2054)
  t581 = extract<15:8>(v2054)
  t582 = extract<63:56>(v2051)
  t583 = extract<55:48>(v2051)
  t584 = extract<47:40>(v2051)
  t585 = extract<39:32>(v2051)
  t586 = extract<31:24>(v2051)
  t587 = extract<23:16>(v2051)
  t588 = extract<15:8>(v2051)
  t589 = extract<63:56>(v2247)
  t590 = extract<55:48>(v2247)
  t591 = extract<47:40>(v2247)
  t592 = extract<39:32>(v2247)
  t593 = extract<31:24>(v2247)
  t594 = extract<23:16>(v2247)
  t595 = extract<15:8>(v2247)
  t596 = extract<63:56>(v2058)
  t597 = extract<55:48>(v2058)
  t598 = extract<47:40>(v2058)
  t599 = extract<39:32>(v2058)
  t600 = extract<31:24>(v2058)
  t601 = extract<23:16>(v2058)
  t602 = extract<15:8>(v2058)
  t603 = extract<63:56>(v2053)
  t604 = extract<55:48>(v2053)
  t605 = extract<47:40>(v2053)
  t606 = extract<39:32>(v2053)
  t607 = extract<31:24>(v2053)
  t608 = extract<23:16>(v2053)
  t609 = extract<15:8>(v2053)
  t610 = extract<63:56>(v2057)
  t611 = extract<55:48>(v2057)
  t612 = extract<47:40>(v2057)
  t613 = extract<39:32>(v2057)
  t614 = extract<31:24>(v2057)
  t615 = extract<23:16>(v2057)
  t616 = extract<15:8>(v2057)
  t617 = extract<63:56>(v2820)
  t618 = extract<55:48>(v2820)
  t619 = extract<47:40>(v2820)
  t620 = extract<39:32>(v2820)
  t621 = extract<31:24>(v2820)
  t622 = extract<23:16>(v2820)
  t623 = extract<15:8>(v2820)
  t624 = extract<63:56>(v2846)
  t625 = extract<55:48>(v2846)
  t626 = extract<47:40>(v2846)
  t627 = extract<39:32>(v2846)
  t628 = extract<31:24>(v2846)
  t629 = extract<23:16>(v2846)
  t630 = extract<15:8>(v2846)
  t631 = extract<31:0>(v2818)
  t632 = (v2863 & 0x3fffff)
  t633 = extract<31:0>((0x50 + v2818))
  t634 = (v2874 & 0x3fffff)
  t635 = extract<31:0>(v2887)
  t636 = (v2894 & 0x3fffff)
  t637 = (v2877 - v2866)
  t638 = (extract<31:0>(v2887) + zext<?>(v2907))
  t639 = (0x3fffff & v2913)
  t640 = (v2922 - v2897)
  t641 = (extract<31:0>(v2946) + zext<?>(v2955))
  t642 = extract<63:56>(v3069)
  t643 = extract<55:48>(v3069)
  t644 = extract<47:40>(v3069)
  t645 = extract<39:32>(v3069)
  t646 = extract<31:24>(v3069)
  t647 = extract<23:16>(v3069)
  t648 = extract<15:8>(v3069)
  t649 = extract<63:56>(v3082)
  t650 = extract<55:48>(v3082)
  t651 = extract<47:40>(v3082)
  t652 = extract<39:32>(v3082)
  t653 = extract<31:24>(v3082)
  t654 = extract<23:16>(v3082)
  t655 = extract<15:8>(v3082)
  t656 = extract<63:56>(v3099)
  t657 = extract<55:48>(v3099)
  t658 = extract<47:40>(v3099)
  t659 = extract<39:32>(v3099)
  t660 = extract<31:24>(v3099)
  t661 = extract<23:16>(v3099)
  t662 = extract<15:8>(v3099)
  t663 = extract<63:56>(v3112)
  t664 = extract<55:48>(v3112)
  t665 = extract<47:40>(v3112)
  t666 = extract<39:32>(v3112)
  t667 = extract<31:24>(v3112)
  t668 = extract<23:16>(v3112)
  t669 = extract<15:8>(v3112)
  t670 = extract<63:56>(v3125)
  t671 = extract<55:48>(v3125)
  t672 = extract<47:40>(v3125)
  t673 = extract<39:32>(v3125)
  t674 = extract<31:24>(v3125)
  t675 = extract<23:16>(v3125)
  t676 = extract<15:8>(v3125)
  t677 = (v3639 - v3646)
  t678 = (extract<31:0>(v3665) & extract<31:0>(v3588))
  t679 = extract<63:56>(v4394)
  t680 = extract<55:48>(v4394)
  t681 = extract<47:40>(v4394)
  t682 = extract<39:32>(v4394)
  t683 = extract<31:24>(v4394)
  t684 = extract<23:16>(v4394)
  t685 = extract<15:8>(v4394)
  t686 = extract<63:56>(v5024)
  t687 = extract<55:48>(v5024)
  t688 = extract<47:40>(v5024)
  t689 = extract<39:32>(v5024)
  t690 = extract<31:24>(v5024)
  t691 = extract<23:16>(v5024)
  t692 = extract<15:8>(v5024)
  t693 = extract<63:56>(v5149)
  t694 = extract<55:48>(v5149)
  t695 = extract<47:40>(v5149)
  t696 = extract<39:32>(v5149)
  t697 = extract<31:24>(v5149)
  t698 = extract<23:16>(v5149)
  t699 = extract<15:8>(v5149)
  t700 = extract<63:56>(v5395)
  t701 = extract<55:48>(v5395)
  t702 = extract<47:40>(v5395)
  t703 = extract<39:32>(v5395)
  t704 = extract<31:24>(v5395)
  t705 = extract<23:16>(v5395)
  t706 = extract<15:8>(v5395)
  t707 = extract<63:56>(v5319)
  t708 = extract<55:48>(v5319)
  t709 = extract<47:40>(v5319)
  t710 = extract<39:32>(v5319)
  t711 = extract<31:24>(v5319)
  t712 = extract<23:16>(v5319)
  t713 = extract<15:8>(v5319)
  t714 = extract<63:56>(v5458)
  t715 = extract<55:48>(v5458)
  t716 = extract<47:40>(v5458)
  t717 = extract<39:32>(v5458)
  t718 = extract<31:24>(v5458)
  t719 = extract<23:16>(v5458)
  t720 = extract<15:8>(v5458)
  t721 = extract<63:56>(v5491)
  t722 = extract<55:48>(v5491)
  t723 = extract<47:40>(v5491)
  t724 = extract<39:32>(v5491)
  t725 = extract<31:24>(v5491)
  t726 = extract<23:16>(v5491)
  t727 = extract<15:8>(v5491)
  t728 = extract<63:56>(v5542)
  t729 = extract<55:48>(v5542)
  t730 = extract<47:40>(v5542)
  t731 = extract<39:32>(v5542)
  t732 = extract<31:24>(v5542)
  t733 = extract<23:16>(v5542)
  t734 = extract<15:8>(v5542)
  t735 = extract<63:56>(v5577)
  t736 = extract<55:48>(v5577)
  t737 = extract<47:40>(v5577)
  t738 = extract<39:32>(v5577)
  t739 = extract<31:24>(v5577)
  t740 = extract<23:16>(v5577)
  t741 = extract<15:8>(v5577)
  t742 = extract<63:56>(v5614)
  t743 = extract<55:48>(v5614)
  t744 = extract<47:40>(v5614)
  t745 = extract<39:32>(v5614)
  t746 = extract<31:24>(v5614)
  t747 = extract<23:16>(v5614)
  t748 = extract<15:8>(v5614)
  t749 = extract<63:56>(v5795)
  t750 = extract<55:48>(v5795)
  t751 = extract<47:40>(v5795)
  t752 = extract<39:32>(v5795)
  t753 = extract<31:24>(v5795)
  t754 = extract<23:16>(v5795)
  t755 = extract<15:8>(v5795)
  t756 = extract<63:56>(v6097)
  t757 = extract<55:48>(v6097)
  t758 = extract<47:40>(v6097)
  t759 = extract<39:32>(v6097)
  t760 = extract<31:24>(v6097)
  t761 = extract<23:16>(v6097)
  t762 = extract<15:8>(v6097)
  t763 = extract<63:56>(v6118)
  t764 = extract<55:48>(v6118)
  t765 = extract<47:40>(v6118)
  t766 = extract<39:32>(v6118)
  t767 = extract<31:24>(v6118)
  t768 = extract<23:16>(v6118)
  t769 = extract<15:8>(v6118)
  t770 = (v6179 - v6181)
  t771 = extract<63:56>(v6213)
  t772 = extract<55:48>(v6213)
  t773 = extract<47:40>(v6213)
  t774 = extract<39:32>(v6213)
  t775 = extract<31:24>(v6213)
  t776 = extract<23:16>(v6213)
  t777 = extract<15:8>(v6213)
  t778 = extract<31:0>(v6230)
  t779 = (v6236 & 0x1ffff)
  t780 = extract<63:56>(v6240)
  t781 = extract<55:48>(v6240)
  t782 = extract<47:40>(v6240)
  t783 = extract<39:32>(v6240)
  t784 = extract<31:24>(v6239)
  t785 = extract<23:16>(v6239)
  t786 = extract<15:8>(v6239)
  t787 = (v6239 << 0x4)
  t788 = (extract<31:0>(v6270) & 0x1ffff)
  t789 = extract<63:56>(v6278)
  t790 = extract<55:48>(v6278)
  t791 = extract<47:40>(v6278)
  t792 = extract<39:32>(v6278)
  t793 = extract<31:24>(v6277)
  t794 = extract<23:16>(v6277)
  t795 = extract<15:8>(v6277)
  t796 = (v6277 >> 0xd)
  t797 = (0x1ffff & extract<31:0>(v6320))
  t798 = extract<63:56>(v6328)
  t799 = extract<55:48>(v6328)
  t800 = extract<47:40>(v6328)
  t801 = extract<39:32>(v6328)
  t802 = extract<31:24>(v6327)
  t803 = extract<23:16>(v6327)
  t804 = extract<15:8>(v6327)
  t805 = (v6327 << 0x4)
  t806 = (v6348 | v6312)
  t807 = (extract<31:0>(v6320) >> 0x11)
  t808 = extract<63:56>(v6365)
  t809 = extract<55:48>(v6365)
  t810 = extract<47:40>(v6365)
  t811 = extract<39:32>(v6365)
  t812 = extract<31:24>(v6364)
  t813 = extract<23:16>(v6364)
  t814 = extract<15:8>(v6364)
  t815 = (v6261 - v6401)
  t816 = (extract<31:0>(v6436) + extract<31:0>(v6392))
  t817 = (extract<31:0>(v6472) + extract<31:0>(v6465))
  t818 = (v6414 - v6503)
  t819 = (v6520 - v6503)
  t820 = ((extract<31:0>(v6542) + v6479) + zext<?>(v6546))
  t821 = extract<63:56>(v6653)
  t822 = extract<55:48>(v6653)
  t823 = extract<47:40>(v6653)
  t824 = extract<39:32>(v6653)
  t825 = extract<31:24>(v6653)
  t826 = extract<23:16>(v6653)
  t827 = extract<15:8>(v6653)
  t828 = extract<63:56>(v6678)
  t829 = extract<55:48>(v6678)
  t830 = extract<47:40>(v6678)
  t831 = extract<39:32>(v6678)
  t832 = extract<31:24>(v6678)
  t833 = extract<23:16>(v6678)
  t834 = extract<15:8>(v6678)
  t835 = extract<63:56>(v6699)
  t836 = extract<55:48>(v6699)
  t837 = extract<47:40>(v6699)
  t838 = extract<39:32>(v6699)
  t839 = extract<31:24>(v6699)
  t840 = extract<23:16>(v6699)
  t841 = extract<15:8>(v6699)
  t842 = extract<63:56>(v6753)
  t843 = extract<55:48>(v6753)
  t844 = extract<47:40>(v6753)
  t845 = extract<39:32>(v6753)
  t846 = extract<31:24>(v6753)
  t847 = extract<23:16>(v6753)
  t848 = extract<15:8>(v6753)
  t849 = extract<63:56>(v6179)
  t850 = extract<55:48>(v6179)
  t851 = extract<47:40>(v6179)
  t852 = extract<39:32>(v6179)
  t853 = extract<31:24>(v6179)
  t854 = extract<23:16>(v6179)
  t855 = extract<15:8>(v6179)
  t856 = (v6179 - v6780)
  t857 = ((v6795 == 1) ? 0x1 : 0x0)
  t858 = (v6179 - v6805)
  t859 = extract<63:56>(v6497)
  t860 = extract<55:48>(v6497)
  t861 = extract<47:40>(v6497)
  t862 = extract<39:32>(v6497)
  t863 = extract<31:24>(v6497)
  t864 = extract<23:16>(v6497)
  t865 = extract<15:8>(v6497)
  t866 = (v6490 - v6503)
  t867 = (v6908 - v6503)
  t868 = ((extract<31:0>(v6930) + v6479) + zext<?>(v6934))
  t869 = extract<63:56>(v7260)
  t870 = extract<55:48>(v7260)
  t871 = extract<47:40>(v7260)
  t872 = extract<39:32>(v7260)
  t873 = extract<31:24>(v7260)
  t874 = extract<23:16>(v7260)
  t875 = extract<15:8>(v7260)
  t876 = (v7363 - v7370)
  t877 = extract<63:56>(v7398)
  t878 = extract<55:48>(v7398)
  t879 = extract<47:40>(v7398)
  t880 = extract<39:32>(v7398)
  t881 = extract<31:24>(v7398)
  t882 = extract<23:16>(v7398)
  t883 = extract<15:8>(v7398)
  t884 = extract<63:56>(v7411)
  t885 = extract<55:48>(v7411)
  t886 = extract<47:40>(v7411)
  t887 = extract<39:32>(v7411)
  t888 = extract<31:24>(v7411)
  t889 = extract<23:16>(v7411)
  t890 = extract<15:8>(v7411)
  t891 = extract<63:56>(v7424)
  t892 = extract<55:48>(v7424)
  t893 = extract<47:40>(v7424)
  t894 = extract<39:32>(v7424)
  t895 = extract<31:24>(v7424)
  t896 = extract<23:16>(v7424)
  t897 = extract<15:8>(v7424)
  t898 = extract<63:56>(v7437)
  t899 = extract<55:48>(v7437)
  t900 = extract<47:40>(v7437)
  t901 = extract<39:32>(v7437)
  t902 = extract<31:24>(v7437)
  t903 = extract<23:16>(v7437)
  t904 = extract<15:8>(v7437)
  t905 = extract<63:56>(v7450)
  t906 = extract<55:48>(v7450)
  t907 = extract<47:40>(v7450)
  t908 = extract<39:32>(v7450)
  t909 = extract<31:24>(v7450)
  t910 = extract<23:16>(v7450)
  t911 = extract<15:8>(v7450)
  t912 = extract<63:56>(v7463)
  t913 = extract<55:48>(v7463)
  t914 = extract<47:40>(v7463)
  t915 = extract<39:32>(v7463)
  t916 = extract<31:24>(v7463)
  t917 = extract<23:16>(v7463)
  t918 = extract<15:8>(v7463)
  t919 = (extract<31:0>(v7521) & extract<31:0>(v7310))
  t920 = extract<63:56>(v7564)
  t921 = extract<55:48>(v7564)
  t922 = extract<47:40>(v7564)
  t923 = extract<39:32>(v7564)
  t924 = extract<31:24>(v7563)
  t925 = extract<23:16>(v7563)
  t926 = extract<15:8>(v7563)
  t927 = extract<63:56>(v7731)
  t928 = extract<55:48>(v7731)
  t929 = extract<47:40>(v7731)
  t930 = extract<39:32>(v7731)
  t931 = extract<31:24>(v7731)
  t932 = extract<23:16>(v7731)
  t933 = extract<15:8>(v7731)
  t934 = extract<31:0>(v7746)
  t935 = ((((~(v6816) & ~(v6820)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7751))
  t936 = zext<?>(v7778)
  t937 = extract<63:56>(v7780)
  t938 = extract<55:48>(v7780)
  t939 = extract<47:40>(v7780)
  t940 = extract<39:32>(v7780)
  t941 = extract<31:24>(v7779)
  t942 = extract<23:16>(v7779)
  t943 = extract<15:8>(v7779)
  t944 = extract<63:56>(v7793)
  t945 = extract<55:48>(v7793)
  t946 = extract<47:40>(v7793)
  t947 = extract<39:32>(v7793)
  t948 = extract<31:24>(v7793)
  t949 = extract<23:16>(v7793)
  t950 = extract<15:8>(v7793)
  t951 = (0x2 & (((~(v6816) & ~(v6820)) == 1) ? 0x1 : 0x0))
  t952 = zext<?>(v8044)
  t953 = extract<63:56>(v8046)
  t954 = extract<55:48>(v8046)
  t955 = extract<47:40>(v8046)
  t956 = extract<39:32>(v8046)
  t957 = extract<31:24>(v8045)
  t958 = extract<23:16>(v8045)
  t959 = extract<15:8>(v8045)
  t960 = extract<31:0>(v8352)
  t961 = ((((~(v6192) & ~(v6196)) == 1) ? 0x1 : 0x0) & extract<7:0>(v7751))
  t962 = zext<?>(v8364)
  t963 = extract<63:56>(v8366)
  t964 = extract<55:48>(v8366)
  t965 = extract<47:40>(v8366)
  t966 = extract<39:32>(v8366)
  t967 = extract<31:24>(v8365)
  t968 = extract<23:16>(v8365)
  t969 = extract<15:8>(v8365)
  t970 = (extract<31:0>(v8392) & extract<31:0>(v8352))
  t971 = extract<63:56>(v8395)
  t972 = extract<55:48>(v8395)
  t973 = extract<47:40>(v8395)
  t974 = extract<39:32>(v8395)
  t975 = extract<31:24>(v8394)
  t976 = extract<23:16>(v8394)
  t977 = extract<15:8>(v8394)
  t978 = extract<63:56>(v8500)
  t979 = extract<55:48>(v8500)
  t980 = extract<47:40>(v8500)
  t981 = extract<39:32>(v8500)
  t982 = extract<31:24>(v8500)
  t983 = extract<23:16>(v8500)
  t984 = extract<15:8>(v8500)
  t985 = extract<63:56>(v8532)
  t986 = extract<55:48>(v8532)
  t987 = extract<47:40>(v8532)
  t988 = extract<39:32>(v8532)
  t989 = extract<31:24>(v8532)
  t990 = extract<23:16>(v8532)
  t991 = extract<15:8>(v8532)
  t992 = extract<63:56>(v8666)
  t993 = extract<55:48>(v8666)
  t994 = extract<47:40>(v8666)
  t995 = extract<39:32>(v8666)
  t996 = extract<31:24>(v8666)
  t997 = extract<23:16>(v8666)
  t998 = extract<15:8>(v8666)
  t999 = (~(extract<7:0>(v8687)) | ((v6795 == 1) ? 0x1 : 0x0))
  t1000 = zext<?>(v8763)
  t1001 = (v8764 & v7563)
  t1002 = extract<63:56>(v8855)
  t1003 = extract<55:48>(v8855)
  t1004 = extract<47:40>(v8855)
  t1005 = extract<39:32>(v8855)
  t1006 = extract<31:24>(v8855)
  t1007 = extract<23:16>(v8855)
  t1008 = extract<15:8>(v8855)
  t1009 = extract<63:56>(v8845)
  t1010 = extract<55:48>(v8845)
  t1011 = extract<47:40>(v8845)
  t1012 = extract<39:32>(v8845)
  t1013 = extract<31:24>(v8845)
  t1014 = extract<23:16>(v8845)
  t1015 = extract<15:8>(v8845)
  t1016 = extract<63:56>(v8987)
  t1017 = extract<55:48>(v8987)
  t1018 = extract<47:40>(v8987)
  t1019 = extract<39:32>(v8987)
  t1020 = extract<31:24>(v8987)
  t1021 = extract<23:16>(v8987)
  t1022 = extract<15:8>(v8987)
  t1023 = extract<63:56>(v9100)
  t1024 = extract<55:48>(v9100)
  t1025 = extract<47:40>(v9100)
  t1026 = extract<39:32>(v9100)
  t1027 = extract<31:24>(v9100)
  t1028 = extract<23:16>(v9100)
  t1029 = extract<15:8>(v9100)
  t1030 = extract<63:56>(v9131)
  t1031 = extract<55:48>(v9131)
  t1032 = extract<47:40>(v9131)
  t1033 = extract<39:32>(v9131)
  t1034 = extract<31:24>(v9131)
  t1035 = extract<23:16>(v9131)
  t1036 = extract<15:8>(v9131)
  t1037 = extract<63:56>(v9162)
  t1038 = extract<55:48>(v9162)
  t1039 = extract<47:40>(v9162)
  t1040 = extract<39:32>(v9162)
  t1041 = extract<31:24>(v9162)
  t1042 = extract<23:16>(v9162)
  t1043 = extract<15:8>(v9162)
  t1044 = extract<31:0>(v8900)
  t1045 = extract<63:56>(v9228)
  t1046 = extract<55:48>(v9228)
  t1047 = extract<47:40>(v9228)
  t1048 = extract<39:32>(v9228)
  t1049 = extract<31:24>(v9228)
  t1050 = extract<23:16>(v9228)
  t1051 = extract<15:8>(v9228)
  t1052 = extract<63:56>(v9259)
  t1053 = extract<55:48>(v9259)
  t1054 = extract<47:40>(v9259)
  t1055 = extract<39:32>(v9259)
  t1056 = extract<31:24>(v9259)
  t1057 = extract<23:16>(v9259)
  t1058 = extract<15:8>(v9259)
  t1059 = extract<63:56>(v9278)
  t1060 = extract<55:48>(v9278)
  t1061 = extract<47:40>(v9278)
  t1062 = extract<39:32>(v9278)
  t1063 = extract<31:24>(v9278)
  t1064 = extract<23:16>(v9278)
  t1065 = extract<15:8>(v9278)
  t1066 = (v8767 & 0x1)
  t1067 = (v6277 >> 0x10)
  t1068 = extract<31:0>((v9327 + (v9334 * 0x2)))
  t1069 = (v6364 << 0x12)
  t1070 = (v9341 | v9336)
  t1071 = (v6239 + v6239)
  t1072 = (v9386 - v9382)
  t1073 = (v9349 + zext<?>(v9395))
  t1074 = extract<63:56>(v9453)
  t1075 = extract<55:48>(v9453)
  t1076 = extract<47:40>(v9453)
  t1077 = extract<39:32>(v9453)
  t1078 = extract<31:24>(v9453)
  t1079 = extract<23:16>(v9453)
  t1080 = extract<15:8>(v9453)
  t1081 = extract<63:56>(v9484)
  t1082 = extract<55:48>(v9484)
  t1083 = extract<47:40>(v9484)
  t1084 = extract<39:32>(v9484)
  t1085 = extract<31:24>(v9484)
  t1086 = extract<23:16>(v9484)
  t1087 = extract<15:8>(v9484)
  t1088 = extract<63:56>(v9547)
  t1089 = extract<55:48>(v9547)
  t1090 = extract<47:40>(v9547)
  t1091 = extract<39:32>(v9547)
  t1092 = extract<31:24>(v9547)
  t1093 = extract<23:16>(v9547)
  t1094 = extract<15:8>(v9547)
  t1095 = extract<63:56>(v9612)
  t1096 = extract<55:48>(v9612)
  t1097 = extract<47:40>(v9612)
  t1098 = extract<39:32>(v9612)
  t1099 = extract<31:24>(v9612)
  t1100 = extract<23:16>(v9612)
  t1101 = extract<15:8>(v9612)
  t1102 = extract<63:56>(v9869)
  t1103 = extract<55:48>(v9869)
  t1104 = extract<47:40>(v9869)
  t1105 = extract<39:32>(v9869)
  t1106 = extract<31:24>(v9869)
  t1107 = extract<23:16>(v9869)
  t1108 = extract<15:8>(v9869)
  t1109 = extract<63:56>(v9873)
  t1110 = extract<55:48>(v9873)
  t1111 = extract<47:40>(v9873)
  t1112 = extract<39:32>(v9873)
  t1113 = extract<31:24>(v9873)
  t1114 = extract<23:16>(v9873)
  t1115 = extract<15:8>(v9873)
  t1116 = extract<63:56>(v9893)
  t1117 = extract<55:48>(v9893)
  t1118 = extract<47:40>(v9893)
  t1119 = extract<39:32>(v9893)
  t1120 = extract<31:24>(v9893)
  t1121 = extract<23:16>(v9893)
  t1122 = extract<15:8>(v9893)
  t1123 = extract<63:56>(v9883)
  t1124 = extract<55:48>(v9883)
  t1125 = extract<47:40>(v9883)
  t1126 = extract<39:32>(v9883)
  t1127 = extract<31:24>(v9883)
  t1128 = extract<23:16>(v9883)
  t1129 = extract<15:8>(v9883)
  t1130 = extract<63:56>(v9889)
  t1131 = extract<55:48>(v9889)
  t1132 = extract<47:40>(v9889)
  t1133 = extract<39:32>(v9889)
  t1134 = extract<31:24>(v9889)
  t1135 = extract<23:16>(v9889)
  t1136 = extract<15:8>(v9889)
  t1137 = extract<63:56>(v9847)
  t1138 = extract<55:48>(v9847)
  t1139 = extract<47:40>(v9847)
  t1140 = extract<39:32>(v9847)
  t1141 = extract<31:24>(v9847)
  t1142 = extract<23:16>(v9847)
  t1143 = extract<15:8>(v9847)
  t1144 = extract<63:56>(v9903)
  t1145 = extract<55:48>(v9903)
  t1146 = extract<47:40>(v9903)
  t1147 = extract<39:32>(v9903)
  t1148 = extract<31:24>(v9903)
  t1149 = extract<23:16>(v9903)
  t1150 = extract<15:8>(v9903)
  t1151 = extract<63:56>(v9881)
  t1152 = extract<55:48>(v9881)
  t1153 = extract<47:40>(v9881)
  t1154 = extract<39:32>(v9881)
  t1155 = extract<31:24>(v9881)
  t1156 = extract<23:16>(v9881)
  t1157 = extract<15:8>(v9881)
  t1158 = extract<31:0>(v9853)
  t1159 = extract<31:24>(v9853)
  t1160 = extract<23:16>(v9853)
  t1161 = extract<15:8>(v9853)
  t1162 = extract<7:0>(v9853)
  t1163 = zext<?>(v10091)
  t1164 = (v10176 - v10067)
  t1165 = zext<?>(v10090)
  t1166 = (v10216 - v10067)
  t1167 = zext<?>(v10089)
  t1168 = (v10256 - v10067)
  t1169 = zext<?>(v10088)
  t1170 = (v10296 - v10067)
  t1171 = extract<31:0>(v10321)
  t1172 = extract<31:24>(v9875)
  t1173 = extract<23:16>(v9875)
  t1174 = extract<15:8>(v9875)
  t1175 = extract<7:0>(v9875)
  t1176 = extract<31:0>(v9875)
  t1177 = extract<63:56>(v9863)
  t1178 = extract<55:48>(v9863)
  t1179 = extract<47:40>(v9863)
  t1180 = extract<39:32>(v9863)
  t1181 = extract<31:24>(v9863)
  t1182 = extract<23:16>(v9863)
  t1183 = extract<15:8>(v9863)
  t1184 = extract<63:56>(v10282)
  t1185 = extract<55:48>(v10282)
  t1186 = extract<47:40>(v10282)
  t1187 = extract<39:32>(v10282)
  t1188 = extract<31:24>(v10282)
  t1189 = extract<23:16>(v10282)
  t1190 = extract<15:8>(v10282)
  t1191 = extract<63:56>(v10321)
  t1192 = extract<55:48>(v10321)
  t1193 = extract<47:40>(v10321)
  t1194 = extract<39:32>(v10321)
  t1195 = extract<31:24>(v10321)
  t1196 = extract<23:16>(v10321)
  t1197 = extract<15:8>(v10321)
  t1198 = extract<63:56>(v10080)
  t1199 = extract<55:48>(v10080)
  t1200 = extract<47:40>(v10080)
  t1201 = extract<39:32>(v10080)
  t1202 = extract<31:24>(v10080)
  t1203 = extract<23:16>(v10080)
  t1204 = extract<15:8>(v10080)
  t1205 = extract<63:56>(v10132)
  t1206 = extract<55:48>(v10132)
  t1207 = extract<47:40>(v10132)
  t1208 = extract<39:32>(v10132)
  t1209 = extract<31:24>(v10132)
  t1210 = extract<23:16>(v10132)
  t1211 = extract<15:8>(v10132)
  t1212 = extract<63:56>(v10032)
  t1213 = extract<55:48>(v10032)
  t1214 = extract<47:40>(v10032)
  t1215 = extract<39:32>(v10032)
  t1216 = extract<31:24>(v10032)
  t1217 = extract<23:16>(v10032)
  t1218 = extract<15:8>(v10032)
  t1219 = extract<63:56>(v10527)
  t1220 = extract<55:48>(v10527)
  t1221 = extract<47:40>(v10527)
  t1222 = extract<39:32>(v10527)
  t1223 = extract<31:24>(v10527)
  t1224 = extract<23:16>(v10527)
  t1225 = extract<15:8>(v10527)
  t1226 = extract<63:56>(v10529)
  t1227 = extract<55:48>(v10529)
  t1228 = extract<47:40>(v10529)
  t1229 = extract<39:32>(v10529)
  t1230 = extract<31:24>(v10529)
  t1231 = extract<23:16>(v10529)
  t1232 = extract<15:8>(v10529)
  t1233 = (v10818 & v10803)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180038957: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810006e9: mov rbp, rsp
    rbp = v2783;

    // 0x1810006f3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1810006fb: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x181000700: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181000709: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181000712: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18100071e: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x18100072b: mov edx, r15d
    rdx = t1;

    // 0x18100072e: and edx, ecx
    rdx = t2;

    // 0x181000730: lea eax, [r15 + 0x50]
    rax = t3;

    // 0x181000734: and eax, ecx
    rax = t4;

    // 0x181000736: mov rsi, r15
    rsi = v2818;

    // 0x181000739: shr rsi, 0x16
    rsi = t5;

    // 0x18100073d: mov edi, esi
    rdi = t6;

    // 0x18100073f: and edi, ecx
    rdi = t7;

    // 0x181000743: adc esi, 0
    rsi = t8;

    // 0x181000746: and ecx, esi
    rcx = t9;

    // 0x181000748: shl rsi, 0x16
    rsi = t10;

    // 0x18100074c: or rax, rsi
    rax = t11;

    // 0x18100074f: mov rdx, r15
    rdx = v2818;

    // 0x181000752: shr rdx, 0x2c
    rdx = t12;

    // 0x181000758: adc edx, 0
    rdx = t13;

    // 0x18100075b: shl rdx, 0x2c
    rdx = t14;

    // 0x181000769: and rsi, rax
    rsi = t15;

    // 0x18100076c: or rsi, rdx
    rsi = t16;

    // 0x18100077c: seta dl
    rdx = t17;

    // 0x1810007b3: mov r9, rdi
    r9 = v3053;

    // 0x1810007b6: sub r9, rsi
    r9 = t18;

    // 0x1810007b9: imul r9, rcx
    r9 = v3057;

    // 0x1810007bd: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1810007cc: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1810007db: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1810007e3: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1810007eb: mov r10, qword ptr [r12 + 0xc8]
    r10 = v2051;

    // 0x1810007fa: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x181000806: mov r10, qword ptr [r12 + 0x138]
    r10 = v2053;

    // 0x181000815: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x181000821: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x181000841: mov rsi, rdi
    rsi = v3053;

    // 0x181000847: mov r9, rdi
    r9 = v3177;

    // 0x18100085a: imul r10, rcx
    r10 = v3197;

    // 0x181000885: sub rsi, r11
    rsi = v3175;

    // 0x181000888: mov r14, r11
    r14 = v3164;

    // 0x181000892: imul rsi, rcx
    rsi = v3263;

    // 0x181000896: imul r10, rcx
    r10 = v3255;

    // 0x18100089d: mov r11, r9
    r11 = v3292;

    // 0x1810008aa: mov r8, rdx
    r8 = v3095;

    // 0x1810008ad: xor r8, rdi
    r8 = t19;

    // 0x1810008b0: imul r8, rdi
    r8 = t20;

    // 0x1810008b4: mov rcx, r8
    rcx = v3313;

    // 0x1810008b7: shr rcx, 0x3c
    rcx = t21;

    // 0x1810008bb: mov r9, r8
    r9 = v3313;

    // 0x1810008be: shr r9, 0x20
    r9 = t22;

    // 0x1810008c2: shr r9, cl
    r9 = t23;

    // 0x1810008cf: xor r9, r8
    r9 = t24;

    // 0x1810008d2: imul r9, rdi
    r9 = t25;

    // 0x1810008e0: mov r10, rdx
    r10 = v3095;

    // 0x1810008e3: xor r10, rdi
    r10 = t26;

    // 0x1810008e6: imul r10, rdi
    r10 = t27;

    // 0x1810008ea: mov rcx, r10
    rcx = v3383;

    // 0x1810008ed: shr rcx, 0x3c
    rcx = t28;

    // 0x1810008f1: mov r8, r10
    r8 = v3383;

    // 0x1810008f4: shr r8, 0x20
    r8 = t29;

    // 0x1810008f8: shr r8, cl
    r8 = t30;

    // 0x1810008fb: xor r8, r10
    r8 = t31;

    // 0x1810008fe: imul r8, rdi
    r8 = t32;

    // 0x181000902: xor r9, r8
    r9 = t33;

    // 0x18100090f: add rdi, r9
    rdi = t34;

    // 0x18100091c: mov r11, rdx
    r11 = v3095;

    // 0x18100091f: xor r11, r10
    r11 = t35;

    // 0x181000922: imul r11, r10
    r11 = t36;

    // 0x181000926: mov rcx, r11
    rcx = v3451;

    // 0x181000929: shr rcx, 0x3c
    rcx = t37;

    // 0x18100092d: mov r9, r11
    r9 = v3451;

    // 0x181000930: shr r9, 0x20
    r9 = t38;

    // 0x181000934: shr r9, cl
    r9 = t39;

    // 0x181000937: xor r9, r11
    r9 = t40;

    // 0x18100093a: imul r9, r10
    r9 = t41;

    // 0x18100093e: xor r9, r8
    r9 = t42;

    // 0x18100094b: mov r11, rdx
    r11 = v3095;

    // 0x18100094e: xor r11, r10
    r11 = t43;

    // 0x181000951: imul r11, r10
    r11 = t44;

    // 0x181000955: mov rcx, r11
    rcx = v3509;

    // 0x181000958: shr rcx, 0x3c
    rcx = t45;

    // 0x18100095c: mov rbx, r11
    rbx = v3509;

    // 0x18100095f: shr rbx, 0x20
    rbx = t46;

    // 0x181000963: shr rbx, cl
    rbx = t47;

    // 0x181000970: xor rcx, r9
    rcx = t48;

    // 0x181000973: xor rbx, r11
    rbx = t49;

    // 0x181000976: imul rbx, r10
    rbx = t50;

    // 0x18100097a: xor rbx, r8
    rbx = t51;

    // 0x181000987: xor r9, rbx
    r9 = t52;

    // 0x18100098c: or r9, rcx
    r9 = t53;

    // 0x18100098f: sete bl
    rbx = t54;

    // 0x18100099c: xor rdx, r9
    rdx = t55;

    // 0x18100099f: imul rdx, r9
    rdx = t56;

    // 0x1810009a3: mov rcx, rdx
    rcx = v3599;

    // 0x1810009a6: shr rcx, 0x3c
    rcx = t57;

    // 0x1810009aa: mov r10, rdx
    r10 = v3599;

    // 0x1810009ad: shr r10, 0x20
    r10 = t58;

    // 0x1810009b1: shr r10, cl
    r10 = t59;

    // 0x1810009b4: xor r10, rdx
    r10 = t60;

    // 0x1810009b7: imul r10, r9
    r10 = t61;

    // 0x1810009bb: xor r10, r8
    r10 = t62;

    // 0x1810009d1: sete dl
    rdx = t63;

    // 0x1810009de: mov r9, rcx
    r9 = v3663;

    // 0x1810009e1: mov r10, rcx
    r10 = v3663;

    // 0x1810009e4: xor r9, rsi
    r9 = v3667;

    // 0x1810009eb: mov rcx, r9
    rcx = v3680;

    // 0x1810009f2: mov r8, r9
    r8 = v3680;

    // 0x1810009f9: shr r8, cl
    r8 = v3695;

    // 0x1810009fc: and edx, ebx
    rdx = t64;

    // 0x1810009fe: imul rdx, rdi
    rdx = t65;

    // 0x181000a13: mov r9, r10
    r9 = v3671;

    // 0x181000a16: xor r9, rdi
    r9 = v3732;

    // 0x181000a1d: mov rcx, r9
    rcx = v3743;

    // 0x181000a24: mov rsi, r9
    rsi = v3743;

    // 0x181000a2b: shr rsi, cl
    rsi = v3758;

    // 0x181000a42: mov r9, r10
    r9 = v3671;

    // 0x181000a45: mov r11, r10
    r11 = v3671;

    // 0x181000a48: xor r9, rdi
    r9 = v3790;

    // 0x181000a4f: mov rcx, r9
    rcx = v3803;

    // 0x181000a56: mov r10, r9
    r10 = v3803;

    // 0x181000a6d: mov rbx, rcx
    rbx = v3834;

    // 0x181000aa8: sub r8, rdx
    r8 = t66;

    // 0x181000aab: imul r8, rcx
    r8 = v3914;

    // 0x181000aaf: mov rcx, rbx
    rcx = v3841;

    // 0x181000ac2: mov r9, r11
    r9 = v3794;

    // 0x181000acc: xor r9, rdi
    r9 = v3937;

    // 0x181000ad3: mov rcx, r9
    rcx = v3959;

    // 0x181000ada: mov r10, r9
    r10 = v3959;

    // 0x181000b06: mov r10, rcx
    r10 = v4040;

    // 0x181000b16: mov r9, r11
    r9 = v3794;

    // 0x181000b19: xor r9, rdi
    r9 = v4046;

    // 0x181000b20: mov rcx, r9
    rcx = v4057;

    // 0x181000b27: mov r11, r9
    r11 = v4057;

    // 0x181000b49: add r8, rdx
    r8 = t67;

    // 0x181000b4c: mov rax, r11
    rax = v4115;

    // 0x181000b4f: sub rax, r8
    rax = t68;

    // 0x181000b5c: add rcx, rax
    rcx = t69;

    // 0x181000b63: add rcx, r8
    rcx = v4133;

    // 0x181000b66: mov r10, rcx
    r10 = v4165;

    // 0x181000b73: mov r9, qword ptr [rbp - 0x40]
    r9 = v3138;

    // 0x181000b77: mov rax, r9
    rax = v4177;

    // 0x181000b7a: xor rax, rsi
    rax = v4175;

    // 0x181000b81: mov rcx, rax
    rcx = v4188;

    // 0x181000b88: mov rdx, rax
    rdx = v4188;

    // 0x181000b9f: mov r8, r9
    r8 = v4177;

    // 0x181000ba2: xor r8, rdi
    r8 = v4224;

    // 0x181000ba9: mov rcx, r8
    rcx = v4235;

    // 0x181000bb0: mov rax, r8
    rax = v4235;

    // 0x181000bd2: mov rdi, r9
    rdi = v4177;

    // 0x181000bd5: xor rdi, rsi
    rdi = v4286;

    // 0x181000bdc: mov rcx, rdi
    rcx = v4297;

    // 0x181000be3: mov r8, rdi
    r8 = v4297;

    // 0x181000c28: sub r12, r10
    r12 = t70;

    // 0x181000c2b: mov r11, r10
    r11 = v4173;

    // 0x181000c36: imul r12, rsi
    r12 = v4386;

    // 0x181000c4a: mov rdi, r9
    rdi = v4177;

    // 0x181000c4d: xor rdi, rsi
    rdi = v4422;

    // 0x181000c54: mov rcx, rdi
    rcx = v4433;

    // 0x181000c5b: mov r8, rdi
    r8 = v4433;

    // 0x181000c84: mov r10, rsi
    r10 = v4504;

    // 0x181000c91: mov rdi, r9
    rdi = v4177;

    // 0x181000c94: xor rdi, rsi
    rdi = v4508;

    // 0x181000c9b: mov rcx, rdi
    rcx = v4519;

    // 0x181000ca2: mov r8, rdi
    r8 = v4519;

    // 0x181000cc0: mov rax, r8
    rax = v4579;

    // 0x181000cc3: sub rax, r11
    rax = t71;

    // 0x181000cc6: mov r14, r11
    r14 = v4394;

    // 0x181000ccd: sub rax, r12
    rax = t72;

    // 0x181000cda: add r9, rax
    r9 = t73;

    // 0x181000cf1: mov rdi, r13
    rdi = v2859;

    // 0x181000d06: mov rsi, r15
    rsi = v2818;

    // 0x181000d09: xor rsi, rax
    rsi = t74;

    // 0x181000d0c: imul rsi, rax
    rsi = t75;

    // 0x181000d10: mov rcx, rsi
    rcx = v4674;

    // 0x181000d13: shr rcx, 0x3c
    rcx = t76;

    // 0x181000d17: mov rdx, rsi
    rdx = v4674;

    // 0x181000d1a: shr rdx, 0x20
    rdx = t77;

    // 0x181000d1e: shr rdx, cl
    rdx = t78;

    // 0x181000d21: xor rdx, rsi
    rdx = t79;

    // 0x181000d2e: mov r13, r15
    r13 = v2818;

    // 0x181000d31: xor r13, r10
    r13 = t80;

    // 0x181000d34: imul r13, r10
    r13 = t81;

    // 0x181000d38: mov rcx, r13
    rcx = v4721;

    // 0x181000d3b: shr rcx, 0x3c
    rcx = t82;

    // 0x181000d3f: mov rsi, r13
    rsi = v4721;

    // 0x181000d42: shr rsi, 0x20
    rsi = t83;

    // 0x181000d46: shr rsi, cl
    rsi = t84;

    // 0x181000d49: imul rdx, rax
    rdx = t85;

    // 0x181000d4d: xor rsi, r13
    rsi = t86;

    // 0x181000d50: imul rsi, r10
    rsi = t87;

    // 0x181000d54: xor rsi, rdx
    rsi = t88;

    // 0x181000d61: mov r10, r15
    r10 = v2818;

    // 0x181000d64: xor r10, rax
    r10 = t89;

    // 0x181000d67: imul r10, rax
    r10 = t90;

    // 0x181000d6b: mov rcx, r10
    rcx = v4783;

    // 0x181000d6e: shr rcx, 0x3c
    rcx = t91;

    // 0x181000d72: mov r13, r10
    r13 = v4783;

    // 0x181000d75: shr r13, 0x20
    r13 = t92;

    // 0x181000d79: shr r13, cl
    r13 = t93;

    // 0x181000d86: xor rcx, rsi
    rcx = t94;

    // 0x181000d89: xor r13, r10
    r13 = t95;

    // 0x181000d8c: imul r13, rax
    r13 = t96;

    // 0x181000d90: xor r13, rdx
    r13 = t97;

    // 0x181000d9d: xor r10, r13
    r10 = t98;

    // 0x181000da0: or r10, rcx
    r10 = t99;

    // 0x181000dad: mov rsi, r15
    rsi = v2818;

    // 0x181000db0: xor rsi, rax
    rsi = t100;

    // 0x181000db3: imul rsi, rax
    rsi = t101;

    // 0x181000db7: mov rcx, rsi
    rcx = v4866;

    // 0x181000dba: shr rcx, 0x3c
    rcx = t102;

    // 0x181000dbe: mov r13, rsi
    r13 = v4866;

    // 0x181000dc1: shr r13, 0x20
    r13 = t103;

    // 0x181000dc5: shr r13, cl
    r13 = t104;

    // 0x181000dc8: xor r13, rsi
    r13 = t105;

    // 0x181000dcb: imul r13, rax
    r13 = t106;

    // 0x181000dcf: xor r13, rdx
    r13 = t107;

    // 0x181000ddc: xor rcx, r13
    rcx = t108;

    // 0x181000de5: lea rax, [r12 + r9]
    rax = v4409;

    // 0x181000de9: add rax, r14
    rax = t109;

    // 0x181000df6: sub rsi, rax
    rsi = t110;

    // 0x181000e08: or rcx, r10
    rcx = t111;

    // 0x181000e0b: sete r13b
    r13 = t112;

    // 0x181000e19: xor r15, rdi
    r15 = t113;

    // 0x181000e1c: imul r15, rdi
    r15 = t114;

    // 0x181000e20: mov rcx, r15
    rcx = v4993;

    // 0x181000e23: shr rcx, 0x3c
    rcx = t115;

    // 0x181000e27: mov r10, r15
    r10 = v4993;

    // 0x181000e2a: shr r10, 0x20
    r10 = t116;

    // 0x181000e2e: shr r10, cl
    r10 = t117;

    // 0x181000e3b: mov r14, qword ptr [rbp - 0x10]
    r14 = v3112;

    // 0x181000e3f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3217;

    // 0x181000e4a: xor r10, r15
    r10 = t118;

    // 0x181000e4d: imul r10, rdi
    r10 = t119;

    // 0x181000e51: xor r10, rdx
    r10 = t120;

    // 0x181000e54: mov rcx, r10
    rcx = v5057;

    // 0x181000e57: sub rcx, qword ptr [rbp - 0x60]
    rcx = t121;

    // 0x181000e5b: sub rcx, r12
    rcx = t122;

    // 0x181000e5e: sub rcx, r9
    rcx = v5074;

    // 0x181000e61: sub rcx, rsi
    rcx = v5082;

    // 0x181000e6e: add rdx, rcx
    rdx = t123;

    // 0x181000e71: add rax, qword ptr [rbp - 0x58]
    rax = t124;

    // 0x181000e75: add rax, rsi
    rax = v5108;

    // 0x181000e82: add rcx, rax
    rcx = t125;

    // 0x181000e8d: add rcx, rdx
    rcx = v5126;

    // 0x181000e9e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2859;

    // 0x181000ea5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2833;

    // 0x181000ea9: mov rdx, rsi
    rdx = v5179;

    // 0x181000eac: mov r9, qword ptr [rbp - 0x28]
    r9 = v2820;

    // 0x181000eb0: sub rdx, r9
    rdx = t126;

    // 0x181000eb3: add rdx, rax
    rdx = t127;

    // 0x181000ec0: add rax, rdx
    rax = t128;

    // 0x181000ec3: mov r15, qword ptr [rbp - 0x78]
    r15 = v3894;

    // 0x181000ec7: imul rax, r15
    rax = v5203;

    // 0x181000ed9: sub rdx, r9
    rdx = t129;

    // 0x181000edc: sub rdx, rax
    rdx = t130;

    // 0x181000ee9: add rsi, rdx
    rsi = t131;

    // 0x181000eec: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4086;

    // 0x181000ef4: add rsi, rax
    rsi = v5213;

    // 0x181000ef7: add r9, rsi
    r9 = t132;

    // 0x181000efa: or r11, qword ptr [rbp - 0x38]
    r11 = v4951;

    // 0x181000f02: mov r14, qword ptr [rbp - 0x48]
    r14 = v4396;

    // 0x181000f06: or r14, qword ptr [rbp - 0x18]
    r14 = v5289;

    // 0x181000f0a: mov rdi, r11
    rdi = v5271;

    // 0x181000f0d: or rdi, r14
    rdi = v5291;

    // 0x181000f10: neg rsi
    rsi = t133;

    // 0x181000f13: imul rsi, rdi
    rsi = v5307;

    // 0x181000f17: add rsi, r9
    rsi = t134;

    // 0x181000f24: mov rax, rcx
    rax = v5170;

    // 0x181000f2a: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2846;

    // 0x181000f31: sub rbx, r11
    rbx = t135;

    // 0x181000f3e: add r9, rbx
    r9 = t136;

    // 0x181000f41: mov r12, qword ptr [rbp - 0x80]
    r12 = v4022;

    // 0x181000f66: mov rax, qword ptr [rbp - 0xb0]
    rax = v3342;

    // 0x181000f6d: mov r13, qword ptr [r13 + rax]
    r13 = v5024;

    // 0x181000f72: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x181000f76: mov rax, qword ptr [rbp - 0x10]
    rax = v5149;

    // 0x181000f83: setne sil
    rsi = t137;

    // 0x181000f94: or sil, cl
    rsi = t137;

    // 0x181000f97: and sil, bl
    rsi = t138;

    // 0x181000f9e: or rsi, rdi
    rsi = v5300;

    // 0x181000fa1: imul r9, rsi
    r9 = v5350;

    // 0x181000fa5: add rax, r9
    rax = t139;

    // 0x181000fad: mov rax, qword ptr [rbp - 0xc0]
    rax = v3069;

    // 0x181000fb4: sub rax, r13
    rax = t140;

    // 0x181000fb7: imul rax, rsi
    rax = v5479;

    // 0x181000fbb: add rax, r13
    rax = t141;

    // 0x181000fc6: mov rax, qword ptr [rbp - 0xc8]
    rax = v3082;

    // 0x181000fcd: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3151;

    // 0x181000fd4: sub rax, r9
    rax = t142;

    // 0x181000fda: or rdi, rdx
    rdi = v5522;

    // 0x181000fdd: mov rbx, rdx
    rbx = v5249;

    // 0x181000fe0: imul rdi, rax
    rdi = v5514;

    // 0x181000fe4: add rdi, r9
    rdi = t143;

    // 0x181000fef: mov rax, qword ptr [rbp - 0xd0]
    rax = v3099;

    // 0x181000ff6: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3164;

    // 0x181000ffd: sub rax, rdi
    rax = v5561;

    // 0x181001000: imul rax, rsi
    rax = v5565;

    // 0x181001004: add rax, rdi
    rax = v5573;

    // 0x181001019: imul rax, rsi
    rax = v5596;

    // 0x18100102a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3125;

    // 0x181001031: imul rdi, r9
    rdi = v5612;

    // 0x18100103d: mov rax, qword ptr [rbp - 0x40]
    rax = v3138;

    // 0x181001041: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3794;

    // 0x181001048: sub rax, rcx
    rax = v5629;

    // 0x18100104f: add rax, rcx
    rax = v5631;

    // 0x181001068: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2805;

    // 0x18100106c: mov rsi, r9
    rsi = v5612;

    // 0x18100106f: sub rsi, rdi
    rsi = t144;

    // 0x181001072: add rsi, rax
    rsi = t145;

    // 0x181001075: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4115;

    // 0x18100107c: sub rsi, rcx
    rsi = t146;

    // 0x181001089: add rax, rsi
    rax = t147;

    // 0x18100108c: imul rax, r14
    rax = v5705;

    // 0x181001090: add rax, rcx
    rax = t148;

    // 0x18100109d: sub rdx, rax
    rdx = t149;

    // 0x1810010a5: sub r10, rax
    r10 = t150;

    // 0x1810010a8: sub r10, rdx
    r10 = v5739;

    // 0x1810010b5: add rsi, r10
    rsi = t151;

    // 0x1810010bd: add rax, rdi
    rax = t152;

    // 0x1810010c0: add rax, rdx
    rax = v5769;

    // 0x1810010cd: add rdx, rax
    rdx = t153;

    // 0x1810010d0: add rdx, rsi
    rdx = v5787;

    // 0x1810010db: mov r9, qword ptr [rbp - 0x50]
    r9 = v2833;

    // 0x1810010ef: mov rsi, rdi
    rsi = v5673;

    // 0x181001102: mov r8, qword ptr [rbp - 0x18]
    r8 = v4550;

    // 0x18100110a: add rdx, rax
    rdx = v5846;

    // 0x18100111f: imul rdx, r15
    rdx = v5879;

    // 0x181001134: imul rcx, r15
    rcx = v5887;

    // 0x181001149: sub rcx, rsi
    rcx = v5895;

    // 0x181001159: imul rax, qword ptr [rbp - 0x48]
    rax = v5923;

    // 0x181001172: sub rcx, rdi
    rcx = v5935;

    // 0x18100118a: add rdx, rsi
    rdx = v5979;

    // 0x181001190: add rdx, rdi
    rdx = v5995;

    // 0x181001193: add rdx, r8
    rdx = v6003;

    // 0x1810011a3: add rax, qword ptr [rbp - 0x10]
    rax = t154;

    // 0x1810011ae: pop rbp
    rbp = v2057;

    // 0x1803dc480: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v5860;

    // 0x1803dc488: mov rax, qword ptr [r12 + 0x198]
    rax = v5795;

    // 0x1816ca119: mov rax, qword ptr [r12]
    rax = v5395;

    // 0x1816ca127: add rcx, rax
    rcx = t155;

    // 0x1816ca138: add rdx, rax
    rdx = t156;

    // 0x1816ca143: add rcx, qword ptr [r12 + 0x50]
    rcx = t157;

    // 0x1816ca152: add rax, rcx
    rax = t158;

    // 0x18175d05e: mov rbp, rsp
    rbp = v6157;

    // 0x18175d068: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v6118;

    // 0x18175d07f: seta cl
    rcx = t159;

    // 0x18175d082: mov r11, rcx
    r11 = v6198;

    // 0x18175d089: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18175d0a6: imul r8, rax
    r8 = t160;

    // 0x18175d0af: mov edx, r8d
    rdx = t161;

    // 0x18175d0b2: and edx, eax
    rdx = t162;

    // 0x18175d0c0: shl edx, 4
    rdx = t163;

    // 0x18175d0c3: mov rcx, r8
    rcx = v6230;

    // 0x18175d0c6: shr rcx, 0x11
    rcx = t164;

    // 0x18175d0ca: and ecx, 0x1ffff
    rcx = t165;

    // 0x18175d0d7: mov rax, rcx
    rax = v6278;

    // 0x18175d0da: shl rax, 0x15
    rax = t166;

    // 0x18175d0de: or rax, rdx
    rax = t167;

    // 0x18175d0e1: shr ecx, 0xd
    rcx = t168;

    // 0x18175d0e4: shr r8, 0x22
    r8 = t169;

    // 0x18175d0e8: and edi, r8d
    rdi = t170;

    // 0x18175d0f2: mov esi, edi
    rsi = t170;

    // 0x18175d0f4: shl esi, 4
    rsi = t171;

    // 0x18175d0f7: or esi, ecx
    rsi = t172;

    // 0x18175d0f9: shr r8d, 0x11
    r8 = t173;

    // 0x18175d104: mov rdi, r8
    rdi = v6365;

    // 0x18175d107: shl rdi, 0x15
    rdi = t174;

    // 0x18175d10b: or rdi, rsi
    rdi = t175;

    // 0x18175d118: and r8, rax
    r8 = t176;

    // 0x18175d11b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18175d12d: mov rax, rcx
    rax = v6408;

    // 0x18175d130: and rax, r10
    rax = t177;

    // 0x18175d139: seta r14b
    r14 = t178;

    // 0x18175d13d: lea rsi, [r14 + rdi]
    rsi = t179;

    // 0x18175d141: add r14d, edi
    r14 = t180;

    // 0x18175d144: shl r14, 0x22
    r14 = t181;

    // 0x18175d148: or r14, r8
    r14 = t182;

    // 0x18175d14b: mov rdx, rcx
    rdx = v6408;

    // 0x18175d14e: shr rdx, 0x23
    rdx = t183;

    // 0x18175d152: shr rsi, 1
    rsi = t184;

    // 0x18175d155: add esi, edx
    rsi = t185;

    // 0x18175d161: and r13, r14
    r13 = t186;

    // 0x18175d164: mov rdi, rcx
    rdi = v6408;

    // 0x18175d167: lea r15, [r14 + rcx]
    r15 = t187;

    // 0x18175d16b: mov rdx, r10
    rdx = v6410;

    // 0x18175d16e: and r15, r10
    r15 = t188;

    // 0x18175d171: lea r10, [rcx + r14]
    r10 = t189;

    // 0x18175d175: add r10, 8
    r10 = t190;

    // 0x18175d179: and r10, rdx
    r10 = t191;

    // 0x18175d181: seta dl
    rdx = t192;

    // 0x18175d187: adc edx, esi
    rdx = t193;

    // 0x18175d189: shl rdx, 0x23
    rdx = t194;

    // 0x18175d194: sub r10, rax
    r10 = t195;

    // 0x18175d197: add r10, rdx
    r10 = t196;

    // 0x18175d1a4: xor rax, rbx
    rax = t197;

    // 0x18175d1b1: xor rdx, rbx
    rdx = t198;

    // 0x18175d1b4: sub rdx, rax
    rdx = t199;

    // 0x18175d1c1: add rcx, rdx
    rcx = t200;

    // 0x18175d1d2: mov r9, r12
    r9 = v5393;

    // 0x18175d1e0: add rcx, rax
    rcx = v6588;

    // 0x18175d1ea: imul r10, r11
    r10 = t201;

    // 0x18175d1f8: sub rax, rcx
    rax = t202;

    // 0x18175d202: mov rcx, qword ptr [r9 + 0x80]
    rcx = v5491;

    // 0x18175d209: add rcx, rax
    rcx = t203;

    // 0x18175d229: add rax, qword ptr [r9 + 0x50]
    rax = v2234;

    // 0x18175d234: mov rax, qword ptr [r9 + 0x138]
    rax = v5614;

    // 0x18175d246: sub rax, r8
    rax = t204;

    // 0x18175d271: seta cl
    rcx = t205;

    // 0x18175d274: mov rdx, rcx
    rdx = v6822;

    // 0x18175d282: mov rbx, rdi
    rbx = v6497;

    // 0x18175d285: sub rbx, r8
    rbx = t206;

    // 0x18175d28c: sub rbx, rax
    rbx = v6858;

    // 0x18175d293: add rbx, rax
    rbx = v6776;

    // 0x18175d296: add rbx, r8
    rbx = v6766;

    // 0x18175d299: add r14, rdi
    r14 = t207;

    // 0x18175d29c: add r14, 0x10
    r14 = t208;

    // 0x18175d2aa: and r14, rax
    r14 = t209;

    // 0x18175d2b2: seta al
    rax = t210;

    // 0x18175d2b8: adc eax, esi
    rax = t211;

    // 0x18175d2ba: shl rax, 0x23
    rax = t212;

    // 0x18175d2be: sub r14, rbx
    r14 = t213;

    // 0x18175d2c1: mov rcx, qword ptr [r9 + 8]
    rcx = v2059;

    // 0x18175d2cf: mov r13, rcx
    r13 = v6964;

    // 0x18175d2d2: mov r8, rcx
    r8 = v6964;

    // 0x18175d2d5: xor r13, r15
    r13 = t214;

    // 0x18175d2d8: imul r13, r15
    r13 = t215;

    // 0x18175d2dc: mov rcx, r13
    rcx = v6979;

    // 0x18175d2df: shr rcx, 0x3c
    rcx = t216;

    // 0x18175d2e3: mov rdx, r13
    rdx = v6979;

    // 0x18175d2e6: shr rdx, 0x20
    rdx = t217;

    // 0x18175d2ea: shr rdx, cl
    rdx = t218;

    // 0x18175d2ed: add r14, rax
    r14 = t219;

    // 0x18175d2f0: xor rdx, r13
    rdx = t220;

    // 0x18175d2f3: imul rdx, r15
    rdx = t221;

    // 0x18175d2f7: mov rdi, rdx
    rdi = v7023;

    // 0x18175d304: mov r13, r8
    r13 = v6970;

    // 0x18175d307: xor r13, rdx
    r13 = t222;

    // 0x18175d30a: imul r13, rdx
    r13 = t223;

    // 0x18175d30e: mov rcx, r13
    rcx = v7040;

    // 0x18175d311: shr rcx, 0x3c
    rcx = t224;

    // 0x18175d315: mov r15, r13
    r15 = v7040;

    // 0x18175d318: shr r15, 0x20
    r15 = t225;

    // 0x18175d31c: shr r15, cl
    r15 = t226;

    // 0x18175d31f: xor r15, r13
    r15 = t227;

    // 0x18175d32c: mov rsi, r8
    rsi = v6970;

    // 0x18175d32f: xor rsi, rax
    rsi = t228;

    // 0x18175d332: imul rsi, rax
    rsi = t229;

    // 0x18175d336: mov rcx, rsi
    rcx = v7087;

    // 0x18175d339: shr rcx, 0x3c
    rcx = t230;

    // 0x18175d33d: mov r13, rsi
    r13 = v7087;

    // 0x18175d340: shr r13, 0x20
    r13 = t231;

    // 0x18175d344: shr r13, cl
    r13 = t232;

    // 0x18175d347: imul r15, rdx
    r15 = t233;

    // 0x18175d34b: xor r13, rsi
    r13 = t234;

    // 0x18175d34e: imul r13, rax
    r13 = t235;

    // 0x18175d352: xor r13, r15
    r13 = t236;

    // 0x18175d35f: mov rdx, r8
    rdx = v6970;

    // 0x18175d362: xor rdx, rax
    rdx = t237;

    // 0x18175d365: imul rdx, rax
    rdx = t238;

    // 0x18175d369: mov rcx, rdx
    rcx = v7149;

    // 0x18175d36c: shr rcx, 0x3c
    rcx = t239;

    // 0x18175d370: mov rsi, rdx
    rsi = v7149;

    // 0x18175d373: shr rsi, 0x20
    rsi = t240;

    // 0x18175d377: shr rsi, cl
    rsi = t241;

    // 0x18175d384: xor rcx, r13
    rcx = t242;

    // 0x18175d387: xor rsi, rdx
    rsi = t243;

    // 0x18175d38a: imul rsi, rax
    rsi = t244;

    // 0x18175d38e: xor rsi, r15
    rsi = t245;

    // 0x18175d39b: xor rax, rsi
    rax = t246;

    // 0x18175d39e: imul r14, qword ptr [rbp - 0x10]
    r14 = t247;

    // 0x18175d3c5: xor rdi, r15
    rdi = t248;

    // 0x18175d3d9: add r12, r11
    r12 = v7278;

    // 0x18175d3dc: add r12, rdi
    r12 = t249;

    // 0x18175d3e2: or rax, rcx
    rax = t250;

    // 0x18175d3e5: sete r13b
    r13 = t251;

    // 0x18175d3f3: mov rdx, r8
    rdx = v6970;

    // 0x18175d3f6: xor rdx, rax
    rdx = t252;

    // 0x18175d3f9: imul rdx, rax
    rdx = t253;

    // 0x18175d3fd: mov rcx, rdx
    rcx = v7323;

    // 0x18175d400: shr rcx, 0x3c
    rcx = t254;

    // 0x18175d404: mov rsi, rdx
    rsi = v7323;

    // 0x18175d407: shr rsi, 0x20
    rsi = t255;

    // 0x18175d40b: shr rsi, cl
    rsi = t256;

    // 0x18175d40e: xor rsi, rdx
    rsi = t257;

    // 0x18175d411: imul rsi, rax
    rsi = t258;

    // 0x18175d415: xor rsi, r15
    rsi = t259;

    // 0x18175d42e: mov rax, qword ptr [r9]
    rax = v6097;

    // 0x18175d435: mov rax, qword ptr [r9 + 0x38]
    rax = v5319;

    // 0x18175d440: mov rax, qword ptr [r9 + 0x78]
    rax = v5458;

    // 0x18175d44b: mov rax, qword ptr [r9 + 0xa0]
    rax = v5542;

    // 0x18175d459: mov rax, qword ptr [r9 + 0xb8]
    rax = v2054;

    // 0x18175d467: mov rax, qword ptr [r9 + 0xc8]
    rax = v5577;

    // 0x18175d483: mov rax, qword ptr [r9 + 0x170]
    rax = v5645;

    // 0x18175d4a7: sete cl
    rcx = t260;

    // 0x18175d4aa: mov rdi, rcx
    rdi = v7519;

    // 0x18175d4b7: mov rdx, rsi
    rdx = v7517;

    // 0x18175d4ba: xor rdx, rax
    rdx = v7523;

    // 0x18175d4c1: mov rcx, rdx
    rcx = v7534;

    // 0x18175d4c8: mov r10, rdx
    r10 = v7534;

    // 0x18175d4d2: and edi, r13d
    rdi = t261;

    // 0x18175d4d5: mov r9, rdi
    r9 = v7564;

    // 0x18175d4ed: mov rdx, rsi
    rdx = v7517;

    // 0x18175d4f0: xor rdx, rax
    rdx = v7595;

    // 0x18175d4f7: mov rcx, rdx
    rcx = v7606;

    // 0x18175d4fe: mov rdi, rdx
    rdi = v7606;

    // 0x18175d51c: mov rdx, rsi
    rdx = v7517;

    // 0x18175d51f: mov rbx, rsi
    rbx = v7517;

    // 0x18175d522: xor rdx, rax
    rdx = v7653;

    // 0x18175d529: mov rcx, rdx
    rcx = v7666;

    // 0x18175d530: mov rsi, rdx
    rsi = v7666;

    // 0x18175d55e: imul r12, r9
    r12 = t262;

    // 0x18175d566: mov r15, qword ptr [rbp - 0x18]
    r15 = v6822;

    // 0x18175d56a: mov edx, r15d
    rdx = t263;

    // 0x18175d56d: mov r9, qword ptr [rbp - 0x30]
    r9 = v6179;

    // 0x18175d571: and dl, r9b
    rdx = t264;

    // 0x18175d574: sub r11, r12
    r11 = t265;

    // 0x18175d581: add r12, r11
    r12 = t266;

    // 0x18175d584: movzx edx, dl
    rdx = t267;

    // 0x18175d58b: imul r12, rdx
    r12 = t268;

    // 0x18175d59f: mov rsi, rbx
    rsi = v7657;

    // 0x18175d5a9: xor rsi, rdx
    rsi = v7806;

    // 0x18175d5b0: mov rcx, rsi
    rcx = v7828;

    // 0x18175d5b7: mov r10, rsi
    r10 = v7828;

    // 0x18175d5be: shr r10, cl
    r10 = v7843;

    // 0x18175d5e8: mov r10, rcx
    r10 = v7898;

    // 0x18175d5f9: mov rdx, rbx
    rdx = v7657;

    // 0x18175d5fc: xor rdx, rax
    rdx = v7918;

    // 0x18175d603: mov rcx, rdx
    rcx = v7929;

    // 0x18175d60a: mov rsi, rdx
    rsi = v7929;

    // 0x18175d61e: add rsi, r11
    rsi = t269;

    // 0x18175d625: sub rsi, r12
    rsi = t270;

    // 0x18175d632: add r14, rsi
    r14 = t271;

    // 0x18175d638: and cl, r15b
    rcx = t272;

    // 0x18175d63f: mov rdx, r11
    rdx = v7760;

    // 0x18175d642: sub rdx, r12
    rdx = t273;

    // 0x18175d645: sub rdx, r14
    rdx = v8028;

    // 0x18175d648: movzx eax, cl
    rax = t274;

    // 0x18175d659: add r10, rdx
    r10 = t275;

    // 0x18175d65c: imul r10, rax
    r10 = t276;

    // 0x18175d660: sub rdx, r10
    rdx = t277;

    // 0x18175d66d: mov r15, r8
    r15 = v6970;

    // 0x18175d670: mov rdi, r8
    rdi = v6970;

    // 0x18175d673: xor rdi, rsi
    rdi = t278;

    // 0x18175d676: imul rdi, rsi
    rdi = t279;

    // 0x18175d67a: mov rcx, rdi
    rcx = v8094;

    // 0x18175d67d: shr rcx, 0x3c
    rcx = t280;

    // 0x18175d681: mov rax, rdi
    rax = v8094;

    // 0x18175d684: shr rax, 0x20
    rax = t281;

    // 0x18175d688: shr rax, cl
    rax = t282;

    // 0x18175d695: add r13, rdx
    r13 = t283;

    // 0x18175d698: xor rax, rdi
    rax = t284;

    // 0x18175d69b: imul rax, rsi
    rax = t285;

    // 0x18175d6a9: mov rsi, r8
    rsi = v6970;

    // 0x18175d6ac: xor rsi, rdx
    rsi = t286;

    // 0x18175d6af: imul rsi, rdx
    rsi = t287;

    // 0x18175d6b3: mov rcx, rsi
    rcx = v8155;

    // 0x18175d6b6: shr rcx, 0x3c
    rcx = t288;

    // 0x18175d6ba: mov rdi, rsi
    rdi = v8155;

    // 0x18175d6bd: shr rdi, 0x20
    rdi = t289;

    // 0x18175d6c1: shr rdi, cl
    rdi = t290;

    // 0x18175d6c4: xor rdi, rsi
    rdi = t291;

    // 0x18175d6c7: imul rdi, rdx
    rdi = t292;

    // 0x18175d6cb: xor rax, rdi
    rax = t293;

    // 0x18175d6d8: mov rsi, r8
    rsi = v6970;

    // 0x18175d6db: xor rsi, rdx
    rsi = t294;

    // 0x18175d6de: imul rsi, rdx
    rsi = t295;

    // 0x18175d6e2: mov rcx, rsi
    rcx = v8213;

    // 0x18175d6e5: shr rcx, 0x3c
    rcx = t296;

    // 0x18175d6e9: mov rbx, rsi
    rbx = v8213;

    // 0x18175d6ec: shr rbx, 0x20
    rbx = t297;

    // 0x18175d6f0: shr rbx, cl
    rbx = t298;

    // 0x18175d6fd: xor rcx, rax
    rcx = t299;

    // 0x18175d700: xor rbx, rsi
    rbx = t300;

    // 0x18175d703: imul rbx, rdx
    rbx = t301;

    // 0x18175d707: xor rbx, rdi
    rbx = t302;

    // 0x18175d714: xor rax, rbx
    rax = t303;

    // 0x18175d717: or rax, rcx
    rax = t304;

    // 0x18175d724: mov rsi, r8
    rsi = v6970;

    // 0x18175d727: xor rsi, rdx
    rsi = t305;

    // 0x18175d72a: imul rsi, rdx
    rsi = t306;

    // 0x18175d72e: mov rcx, rsi
    rcx = v8296;

    // 0x18175d731: shr rcx, 0x3c
    rcx = t307;

    // 0x18175d735: mov rbx, rsi
    rbx = v8296;

    // 0x18175d738: shr rbx, 0x20
    rbx = t308;

    // 0x18175d73c: shr rbx, cl
    rbx = t309;

    // 0x18175d73f: xor rbx, rsi
    rbx = t310;

    // 0x18175d742: imul rbx, rdx
    rbx = t311;

    // 0x18175d746: xor rbx, rdi
    rbx = t312;

    // 0x18175d753: xor rcx, rbx
    rcx = t313;

    // 0x18175d756: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6198;

    // 0x18175d75a: mov edx, esi
    rdx = t314;

    // 0x18175d75c: and dl, r9b
    rdx = t315;

    // 0x18175d75f: movzx r12d, dl
    r12 = t316;

    // 0x18175d763: imul r13, r12
    r13 = t317;

    // 0x18175d76b: or rcx, rax
    rcx = t318;

    // 0x18175d773: sete al
    rax = t319;

    // 0x18175d776: and eax, esi
    rax = t320;

    // 0x18175d77c: mov r8, qword ptr [rbp - 0x28]
    r8 = v6753;

    // 0x18175d780: mov r9, r8
    r9 = v8413;

    // 0x18175d783: mov rsi, r15
    rsi = v8083;

    // 0x18175d786: sub r9, r15
    r9 = t321;

    // 0x18175d789: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6642;

    // 0x18175d791: add r9, r15
    r9 = v8083;

    // 0x18175d79e: xor rsi, rax
    rsi = t322;

    // 0x18175d7a1: imul rsi, rax
    rsi = t323;

    // 0x18175d7a5: mov rcx, rsi
    rcx = v8450;

    // 0x18175d7a8: shr rcx, 0x3c
    rcx = t324;

    // 0x18175d7ac: mov rdx, rsi
    rdx = v8450;

    // 0x18175d7af: shr rdx, 0x20
    rdx = t325;

    // 0x18175d7b3: shr rdx, cl
    rdx = t326;

    // 0x18175d7c0: imul rax, r8
    rax = t327;

    // 0x18175d7c4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8395;

    // 0x18175d7c8: mov r15, rcx
    r15 = v8485;

    // 0x18175d7cb: or r15, r12
    r15 = t328;

    // 0x18175d7ce: imul rax, r15
    rax = t329;

    // 0x18175d7d2: add rax, r8
    rax = t330;

    // 0x18175d7d9: xor rdx, rsi
    rdx = t331;

    // 0x18175d7e6: imul rdx, rax
    rdx = t332;

    // 0x18175d7ea: xor rdx, rdi
    rdx = t333;

    // 0x18175d7f1: add r11, rdx
    r11 = t334;

    // 0x18175d7f4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7793;

    // 0x18175d7f8: sub r11, rdx
    r11 = t335;

    // 0x18175d7fb: sub r11, r10
    r11 = t336;

    // 0x18175d7fe: sub r11, r14
    r11 = v8568;

    // 0x18175d801: sub r11, r13
    r11 = t337;

    // 0x18175d80e: add rdi, r11
    rdi = t338;

    // 0x18175d811: mov rax, qword ptr [rbp - 0x78]
    rax = v7241;

    // 0x18175d815: add rax, qword ptr [rbp - 0x58]
    rax = v7398;

    // 0x18175d819: add rax, qword ptr [rbp - 0x80]
    rax = t339;

    // 0x18175d81d: add rax, rdx
    rax = t340;

    // 0x18175d820: add rax, r14
    rax = v8620;

    // 0x18175d823: add rax, r10
    rax = t341;

    // 0x18175d826: add rax, r13
    rax = t342;

    // 0x18175d833: add rdx, rax
    rdx = t343;

    // 0x18175d836: imul rdi, rcx
    rdi = t344;

    // 0x18175d83a: add rdx, rdi
    rdx = t345;

    // 0x18175d84b: mov rax, qword ptr [rbp - 0x30]
    rax = v6179;

    // 0x18175d84f: xor r14, rax
    r14 = t346;

    // 0x18175d852: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7411;

    // 0x18175d859: sub rcx, r14
    rcx = t347;

    // 0x18175d866: add r13, rcx
    r13 = t348;

    // 0x18175d873: xor rcx, rax
    rcx = t349;

    // 0x18175d880: xor r11, rax
    r11 = t350;

    // 0x18175d88d: xor r10, rax
    r10 = t351;

    // 0x18175d890: not al
    rax = t352;

    // 0x18175d892: or al, byte ptr [rbp - 1]
    rax = t353;

    // 0x18175d895: mov r8, rbx
    r8 = v8427;

    // 0x18175d898: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7564;

    // 0x18175d89c: or r8, rsi
    r8 = v8754;

    // 0x18175d89f: movzx ebx, al
    rbx = t354;

    // 0x18175d8a2: and ebx, r8d
    rbx = t355;

    // 0x18175d8a5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7780;

    // 0x18175d8a9: or r8, rdx
    r8 = t356;

    // 0x18175d8ac: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7898;

    // 0x18175d8b0: or r8, rdi
    r8 = v8777;

    // 0x18175d8b3: imul r13, r8
    r13 = t357;

    // 0x18175d8b7: sub rcx, r14
    rcx = t358;

    // 0x18175d8ba: sub rcx, r13
    rcx = t359;

    // 0x18175d8c7: add rax, rcx
    rax = t360;

    // 0x18175d8ca: add r13, r14
    r13 = t361;

    // 0x18175d8d7: add rcx, r13
    rcx = t362;

    // 0x18175d8da: imul rax, r15
    rax = t363;

    // 0x18175d8de: add rcx, rax
    rcx = t364;

    // 0x18175d8e1: mov r12, qword ptr [rbp - 0x98]
    r12 = v6638;

    // 0x18175d8e8: mov rax, qword ptr [rbp - 0x10]
    rax = v8666;

    // 0x18175d8f5: mov rax, qword ptr [rbp - 0xa0]
    rax = v7424;

    // 0x18175d8fc: sub rax, r9
    rax = t365;

    // 0x18175d8ff: or rdx, rsi
    rdx = t366;

    // 0x18175d902: imul rax, rdx
    rax = t367;

    // 0x18175d906: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6497;

    // 0x18175d90d: mov rcx, r13
    rcx = v8900;

    // 0x18175d910: sub rcx, r9
    rcx = t368;

    // 0x18175d913: sub r11, r9
    r11 = t369;

    // 0x18175d916: add r9, rax
    r9 = t370;

    // 0x18175d919: sub rcx, rax
    rcx = t371;

    // 0x18175d91c: sub r11, rax
    r11 = t372;

    // 0x18175d91f: mov rax, rdi
    rax = v8784;

    // 0x18175d922: or rax, qword ptr [rbp - 0x20]
    rax = v8046;

    // 0x18175d926: imul rcx, rax
    rcx = t373;

    // 0x18175d92a: add r9, rcx
    r9 = t374;

    // 0x18175d92d: sub r11, rcx
    r11 = t375;

    // 0x18175d93a: add rcx, r11
    rcx = t376;

    // 0x18175d93d: imul rcx, r15
    rcx = t377;

    // 0x18175d941: add rcx, r9
    rcx = t378;

    // 0x18175d949: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t379;

    // 0x18175d951: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6653;

    // 0x18175d958: sub r10, r11
    r10 = t380;

    // 0x18175d95b: sub r10, rdx
    r10 = t381;

    // 0x18175d968: add rcx, r10
    rcx = t382;

    // 0x18175d96b: mov r9, qword ptr [rbp - 0xf8]
    r9 = v6678;

    // 0x18175d972: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7657;

    // 0x18175d979: add r9, rdi
    r9 = v9038;

    // 0x18175d97c: sub r9, rdx
    r9 = t383;

    // 0x18175d97f: add rdx, r11
    rdx = t384;

    // 0x18175d982: imul rcx, rax
    rcx = t385;

    // 0x18175d986: sub r9, rcx
    r9 = t386;

    // 0x18175d989: add rdx, rcx
    rdx = t387;

    // 0x18175d996: add rcx, rdx
    rcx = t388;

    // 0x18175d999: imul r9, r15
    r9 = t389;

    // 0x18175d99d: add rcx, r9
    rcx = t390;

    // 0x18175d9b2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7437;

    // 0x18175d9b9: imul rcx, rdx
    rcx = t391;

    // 0x18175d9bd: imul rcx, r15
    rcx = t392;

    // 0x18175d9c1: add rcx, rdx
    rcx = t393;

    // 0x18175d9d6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7450;

    // 0x18175d9dd: imul rcx, rdx
    rcx = t394;

    // 0x18175d9e1: imul rcx, r15
    rcx = t395;

    // 0x18175d9e5: add rcx, rdx
    rcx = t396;

    // 0x18175d9f0: mov ecx, r13d
    rcx = t397;

    // 0x18175d9f3: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7463;

    // 0x18175d9fa: sub rdx, rcx
    rdx = t398;

    // 0x18175d9fd: imul rdx, r8
    rdx = t399;

    // 0x18175da01: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7504;

    // 0x18175da08: sub rsi, rcx
    rsi = t400;

    // 0x18175da0b: add rcx, rdx
    rcx = t401;

    // 0x18175da0e: sub rsi, rdx
    rsi = t402;

    // 0x18175da11: imul rsi, r15
    rsi = t403;

    // 0x18175da15: add rsi, rcx
    rsi = t404;

    // 0x18175da2a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7476;

    // 0x18175da35: imul rcx, r15
    rcx = t405;

    // 0x18175da39: add rcx, rdx
    rcx = t406;

    // 0x18175da44: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8500;

    // 0x18175da50: and ebx, 1
    rbx = t407;

    // 0x18175da53: or rbx, rax
    rbx = t408;

    // 0x18175da56: mov r9, qword ptr [rbp - 0xd0]
    r9 = v7489;

    // 0x18175da5d: mov rax, rdi
    rax = v9040;

    // 0x18175da60: sub rax, r9
    rax = v9308;

    // 0x18175da67: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6278;

    // 0x18175da6e: mov rax, rcx
    rax = v9322;

    // 0x18175da71: shr ecx, 0x10
    rcx = t409;

    // 0x18175da74: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6328;

    // 0x18175da7b: lea ecx, [rcx + rdx*2]
    rcx = t410;

    // 0x18175da7e: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6365;

    // 0x18175da85: shl edx, 0x12
    rdx = t411;

    // 0x18175da88: or edx, ecx
    rdx = t412;

    // 0x18175da8a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6240;

    // 0x18175da91: add ecx, ecx
    rcx = t413;

    // 0x18175da93: shl rax, 0x12
    rax = t414;

    // 0x18175da97: or rax, rcx
    rax = t415;

    // 0x18175da9a: mov r8, rcx
    r8 = v9360;

    // 0x18175daa7: and rcx, rax
    rcx = t416;

    // 0x18175daad: adc edx, 0
    rdx = t417;

    // 0x18175dab0: shl rdx, 0x22
    rdx = t418;

    // 0x18175dab4: sub rcx, r9
    rcx = v9386;

    // 0x18175dab7: add rcx, rdx
    rcx = t419;

    // 0x18175daba: sub rcx, rbx
    rcx = v9425;

    // 0x18175dabd: imul rcx, r15
    rcx = t420;

    // 0x18175dac1: add rcx, rbx
    rcx = v9441;

    // 0x18175dac4: add rcx, r9
    rcx = v9445;

    // 0x18175dacf: mov rax, qword ptr [rbp - 0x128]
    rax = v6213;

    // 0x18175dae0: imul rcx, rax
    rcx = t421;

    // 0x18175dae4: imul rcx, r15
    rcx = t422;

    // 0x18175dae8: add rcx, rax
    rcx = t423;

    // 0x18175dafd: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7398;

    // 0x18175db01: add rax, rdi
    rax = t424;

    // 0x18175db04: mov r8, qword ptr [rbp - 0x48]
    r8 = v7780;

    // 0x18175db08: imul rax, r8
    rax = t425;

    // 0x18175db16: sub rcx, rax
    rcx = t426;

    // 0x18175db23: add rdx, rax
    rdx = t427;

    // 0x18175db26: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8395;

    // 0x18175db2a: imul rcx, rsi
    rcx = t428;

    // 0x18175db2e: add rdx, rcx
    rdx = t429;

    // 0x18175db39: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7260;

    // 0x18175db40: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8532;

    // 0x18175db44: sub rdx, rcx
    rdx = t430;

    // 0x18175db51: add rax, rdx
    rax = t431;

    // 0x18175db54: add rcx, rdi
    rcx = t432;

    // 0x18175db57: mov rdx, rcx
    rdx = v9588;

    // 0x18175db64: add rcx, rdx
    rcx = t433;

    // 0x18175db67: imul rax, rsi
    rax = t434;

    // 0x18175db6b: add rcx, rax
    rcx = t435;

    // 0x18175db80: mov r11, qword ptr [rbp - 0x40]
    r11 = v6642;

    // 0x18175db92: lea rax, [r11 + rcx]
    rax = v9639;

    // 0x18175db96: imul rax, qword ptr [rbp - 0x50]
    rax = t436;

    // 0x18175db9b: sub r11, rax
    r11 = t437;

    // 0x18175dba8: add rdx, r11
    rdx = t438;

    // 0x18175dbab: imul rdx, r8
    rdx = t439;

    // 0x18175dbaf: sub r11, rdx
    r11 = t440;

    // 0x18175dbbc: add rdi, r11
    rdi = t441;

    // 0x18175dbc4: sub r11, rdi
    r11 = v9669;

    // 0x18175dbd1: add r8, r11
    r8 = t442;

    // 0x18175dbd4: imul r8, qword ptr [rbp - 0x20]
    r8 = t443;

    // 0x18175dbd9: sub r11, r8
    r11 = t444;

    // 0x18175dbe6: add r9, r11
    r9 = t445;

    // 0x18175dbe9: imul r9, qword ptr [rbp - 0x70]
    r9 = t446;

    // 0x18175dbee: sub r11, r9
    r11 = t447;

    // 0x18175dbf1: add r11, rcx
    r11 = t448;

    // 0x18175dbf4: imul r11, rsi
    r11 = t449;

    // 0x18175dbf8: add rax, qword ptr [rbp - 0x100]
    rax = t450;

    // 0x18175dbff: add rax, rdx
    rax = t451;

    // 0x18175dc02: add rax, rdi
    rax = v9763;

    // 0x18175dc05: add rax, r8
    rax = t452;

    // 0x18175dc08: add rax, r9
    rax = t453;

    // 0x18175dc0b: add rax, r11
    rax = t454;

    // 0x18175dc18: add rcx, rax
    rcx = t455;

    // 0x18175dc1b: add rcx, qword ptr [rbp - 0x10]
    rcx = t456;

    // 0x18175dc26: pop rbp
    rbp = v6049;

    // 0x1803ad584: mov rsp, r12
    rsp = v8853;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8845;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8987;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9100;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9131;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9162;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9228;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9259;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9278;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9453;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9484;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180097f90: mov ebp, r8d
    rbp = t457;

    // 0x180097f93: mov rbx, rcx
    rbx = v9861;

    // 0x180097fa0: mov r8, rdx
    r8 = v9863;

    // 0x180097fa3: imul r8, r10
    r8 = t458;

    // 0x180097fa7: mov rsi, r8
    rsi = v10038;

    // 0x180097faa: shr rsi, 0x20
    rsi = t459;

    // 0x180097fae: mov rcx, r8
    rcx = v10038;

    // 0x180097fb1: shr rcx, 0x3c
    rcx = t460;

    // 0x180097fb5: shr rsi, cl
    rsi = t461;

    // 0x180097fc2: xor rsi, r8
    rsi = t462;

    // 0x180097fc5: imul rsi, r10
    rsi = t463;

    // 0x180097fc9: xor rsi, rdx
    rsi = t464;

    // 0x180097fda: imul rcx, rsi
    rcx = t465;

    // 0x180097fe8: xor r14, rcx
    r14 = t466;

    // 0x180097ff5: imul r8, rsi
    r8 = t467;

    // 0x180098003: xor rcx, r8
    rcx = t468;

    // 0x180098010: imul r8, rsi
    r8 = t469;

    // 0x18009801e: xor rdi, r8
    rdi = t470;

    // 0x18009802b: imul r12, rsi
    r12 = t471;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t472;

    // 0x180098038: xor r14, r8
    r14 = t473;

    // 0x18009803b: imul r14, rcx
    r14 = t474;

    // 0x18009803f: add r10, rdi
    r10 = v10132;

    // 0x180098042: mov r8, r12
    r8 = v10141;

    // 0x180098045: xor r8, r10
    r8 = t475;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t476;

    // 0x180098038: xor r14, r8
    r14 = t477;

    // 0x18009803b: imul r14, rcx
    r14 = t478;

    // 0x18009803f: add r10, rdi
    r10 = t479;

    // 0x180098042: mov r8, r12
    r8 = v10141;

    // 0x180098045: xor r8, r10
    r8 = t480;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t481;

    // 0x180098038: xor r14, r8
    r14 = t482;

    // 0x18009803b: imul r14, rcx
    r14 = t483;

    // 0x18009803f: add r10, rdi
    r10 = t484;

    // 0x180098042: mov r8, r12
    r8 = v10141;

    // 0x180098045: xor r8, r10
    r8 = t485;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    r8 = t486;

    // 0x180098038: xor r14, r8
    r14 = t487;

    // 0x18009803b: imul r14, rcx
    r14 = t488;

    // 0x18009803f: add r10, rdi
    r10 = t489;

    // 0x180098042: mov r8, r12
    r8 = v10141;

    // 0x180098045: xor r8, r10
    r8 = t490;

    // 0x180098054: xor r12, rax
    r12 = t491;

    // 0x180098057: mov ecx, r12d
    rcx = t492;

    // 0x18009805d: mov r13, qword ptr [rbx + 8]
    r13 = 0xffffffff00000000;

    // 0x1800980a8: imul rax, rsi
    rax = t493;

    // 0x1800980bb: xor rcx, rdx
    rcx = t494;

    // 0x1800980be: xor rcx, rax
    rcx = t495;

    // 0x1800980cb: imul rax, rsi
    rax = t496;

    // 0x1800980d9: xor rdx, rax
    rdx = t497;

    // 0x1800980e6: imul rax, rsi
    rax = t498;

    // 0x1800980f1: sub r8, rax
    r8 = t499;

    // 0x180185a9d: mov rsi, rdx
    rsi = v10412;

    // 0x180185aa0: mov rbx, rcx
    rbx = v10397;

    // 0x180185aad: mov rdx, rcx
    rdx = v10397;

    // 0x180185ab0: imul rdx, rax
    rdx = t500;

    // 0x180185ab4: mov r15, rdx
    r15 = v10535;

    // 0x180185ab7: shr r15, 0x20
    r15 = t501;

    // 0x180185abb: mov rcx, rdx
    rcx = v10535;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t502;

    // 0x180185ac2: shr r15, cl
    r15 = t503;

    // 0x180185ac5: xor r15, rdx
    r15 = t504;

    // 0x180185ac8: imul r15, rax
    r15 = t505;

    // 0x180185acc: xor r15, rbx
    r15 = t506;

    // 0x180185ad9: imul rax, r15
    rax = t507;

    // 0x180185ae4: neg rax
    rax = t508;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t509;

    // 0x180185b00: neg rax
    rax = t510;

    // 0x180185b11: imul rax, r15
    rax = t511;

    // 0x180185b1c: neg rax
    rax = t512;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t513;

    // 0x180185b38: neg rax
    rax = t514;

    // 0x180185b49: imul rax, r15
    rax = t515;

    // 0x180185b57: xor r8, rbx
    r8 = t516;

    // 0x180185b5a: xor r8, rax
    r8 = t517;

    // 0x180185b67: imul rax, r15
    rax = t518;

    // 0x180185b72: sub r9, rax
    r9 = t519;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001feee0;

    // 0x18000fb79: mov r11, rdx
    r11 = v10652;

    // 0x18000fb7c: mov r9, rcx
    r9 = v10616;

    // 0x18000fb89: mov rdx, r8
    rdx = v10669;

    // 0x18000fb8c: imul rdx, rax
    rdx = t520;

    // 0x18000fb90: mov r10, rdx
    r10 = v10748;

    // 0x18000fb93: shr r10, 0x20
    r10 = t521;

    // 0x18000fb97: mov rcx, rdx
    rcx = v10748;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t522;

    // 0x18000fb9e: shr r10, cl
    r10 = t523;

    // 0x18000fba1: xor r10, rdx
    r10 = t524;

    // 0x18000fba4: imul r10, rax
    r10 = t525;

    // 0x18000fba8: xor r10, r8
    r10 = t526;

    // 0x18000fbb5: imul rax, r10
    rax = t527;

    // 0x18000fbc3: xor rcx, rax
    rcx = t528;

    // 0x18000fbd0: imul rax, r10
    rax = t529;

    // 0x18000fbde: xor r8, rax
    r8 = t530;

    // 0x18000fbeb: imul rax, r10
    rax = t531;

    // 0x18000fbf9: xor rsi, rax
    rsi = t532;

    // 0x18000fbfc: mov r10, rcx
    r10 = v10803;

    // 0x18000fc04: mov rax, r10
    rax = v10840;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t533;
    *(uint8_t*)0x7fff001fee4e = t534;
    *(uint8_t*)0x7fff001fee4d = t535;
    *(uint8_t*)0x7fff001fee4c = t536;
    *(uint8_t*)0x7fff001fee4b = t537;
    *(uint8_t*)0x7fff001fee4a = t538;
    *(uint8_t*)0x7fff001fee49 = t539;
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
    *(uint8_t*)0x7fff001fee7f = t540;
    *(uint8_t*)0x7fff001fee7e = t541;
    *(uint8_t*)0x7fff001fee7d = t542;
    *(uint8_t*)0x7fff001fee7c = t543;
    *(uint8_t*)0x7fff001fee7b = t544;
    *(uint8_t*)0x7fff001fee7a = t545;
    *(uint8_t*)0x7fff001fee79 = t546;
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
    *(uint8_t*)0x7fff001fee27 = t547;
    *(uint8_t*)0x7fff001fee26 = t548;
    *(uint8_t*)0x7fff001fee25 = t549;
    *(uint8_t*)0x7fff001fee24 = t550;
    *(uint8_t*)0x7fff001fee23 = t551;
    *(uint8_t*)0x7fff001fee22 = t552;
    *(uint8_t*)0x7fff001fee21 = t553;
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
    *(uint8_t*)0x7fff001feebf = t554;
    *(uint8_t*)0x7fff001feebe = t555;
    *(uint8_t*)0x7fff001feebd = t556;
    *(uint8_t*)0x7fff001feebc = t557;
    *(uint8_t*)0x7fff001feebb = t558;
    *(uint8_t*)0x7fff001feeba = t559;
    *(uint8_t*)0x7fff001feeb9 = t560;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t561;
    *(uint8_t*)0x7fff001feec6 = t562;
    *(uint8_t*)0x7fff001feec5 = t563;
    *(uint8_t*)0x7fff001feec4 = t564;
    *(uint8_t*)0x7fff001feec3 = t565;
    *(uint8_t*)0x7fff001feec2 = t566;
    *(uint8_t*)0x7fff001feec1 = t567;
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
    *(uint8_t*)0x7fff001feee7 = t568;
    *(uint8_t*)0x7fff001feee6 = t569;
    *(uint8_t*)0x7fff001feee5 = t570;
    *(uint8_t*)0x7fff001feee4 = t571;
    *(uint8_t*)0x7fff001feee3 = t572;
    *(uint8_t*)0x7fff001feee2 = t573;
    *(uint8_t*)0x7fff001feee1 = t574;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t575;
    *(uint8_t*)0x7fff001feefe = t576;
    *(uint8_t*)0x7fff001feefd = t577;
    *(uint8_t*)0x7fff001feefc = t578;
    *(uint8_t*)0x7fff001feefb = t579;
    *(uint8_t*)0x7fff001feefa = t580;
    *(uint8_t*)0x7fff001feef9 = t581;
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
    *(uint8_t*)0x7fff001fef0f = t582;
    *(uint8_t*)0x7fff001fef0e = t583;
    *(uint8_t*)0x7fff001fef0d = t584;
    *(uint8_t*)0x7fff001fef0c = t585;
    *(uint8_t*)0x7fff001fef0b = t586;
    *(uint8_t*)0x7fff001fef0a = t587;
    *(uint8_t*)0x7fff001fef09 = t588;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t589;
    *(uint8_t*)0x7fff001fef36 = t590;
    *(uint8_t*)0x7fff001fef35 = t591;
    *(uint8_t*)0x7fff001fef34 = t592;
    *(uint8_t*)0x7fff001fef33 = t593;
    *(uint8_t*)0x7fff001fef32 = t594;
    *(uint8_t*)0x7fff001fef31 = t595;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t596;
    *(uint8_t*)0x7fff001fef66 = t597;
    *(uint8_t*)0x7fff001fef65 = t598;
    *(uint8_t*)0x7fff001fef64 = t599;
    *(uint8_t*)0x7fff001fef63 = t600;
    *(uint8_t*)0x7fff001fef62 = t601;
    *(uint8_t*)0x7fff001fef61 = t602;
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
    *(uint8_t*)0x7fff001fef7f = t603;
    *(uint8_t*)0x7fff001fef7e = t604;
    *(uint8_t*)0x7fff001fef7d = t605;
    *(uint8_t*)0x7fff001fef7c = t606;
    *(uint8_t*)0x7fff001fef7b = t607;
    *(uint8_t*)0x7fff001fef7a = t608;
    *(uint8_t*)0x7fff001fef79 = t609;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t610;
    *(uint8_t*)0x7fff001fefbe = t611;
    *(uint8_t*)0x7fff001fefbd = t612;
    *(uint8_t*)0x7fff001fefbc = t613;
    *(uint8_t*)0x7fff001fefbb = t614;
    *(uint8_t*)0x7fff001fefba = t615;
    *(uint8_t*)0x7fff001fefb9 = t616;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b13ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180038968: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180038976: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18003898b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1810006e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t610;
    *(uint8_t*)0x7fff001fee36 = t611;
    *(uint8_t*)0x7fff001fee35 = t612;
    *(uint8_t*)0x7fff001fee34 = t613;
    *(uint8_t*)0x7fff001fee33 = t614;
    *(uint8_t*)0x7fff001fee32 = t615;
    *(uint8_t*)0x7fff001fee31 = t616;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810006f7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x181000705: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t617;
    *(uint8_t*)0x7fff001fee0e = t618;
    *(uint8_t*)0x7fff001fee0d = t619;
    *(uint8_t*)0x7fff001fee0c = t620;
    *(uint8_t*)0x7fff001fee0b = t621;
    *(uint8_t*)0x7fff001fee0a = t622;
    *(uint8_t*)0x7fff001fee09 = t623;
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x18100070e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x181000717: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t624;
    *(uint8_t*)0x7fff001fed56 = t625;
    *(uint8_t*)0x7fff001fed55 = t626;
    *(uint8_t*)0x7fff001fed54 = t627;
    *(uint8_t*)0x7fff001fed53 = t628;
    *(uint8_t*)0x7fff001fed52 = t629;
    *(uint8_t*)0x7fff001fed51 = t630;
    *(uint64_t*)0x7fff001fed50 = v2846;

    // 0x18100072b: mov edx, r15d
    *(bytes<0>*)<sym> = t631;

    // 0x18100072e: and edx, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x181000730: lea eax, [r15 + 0x50]
    *(bytes<0>*)<sym> = t633;

    // 0x181000734: and eax, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x18100073d: mov edi, esi
    *(bytes<0>*)<sym> = t635;

    // 0x18100073f: and edi, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x181000741: cmp eax, edx
    *(bytes<0>*)<sym> = t637;

    // 0x181000743: adc esi, 0
    *(bytes<0>*)<sym> = t638;

    // 0x181000746: and ecx, esi
    *(bytes<0>*)<sym> = t639;

    // 0x181000756: cmp ecx, edi
    *(bytes<0>*)<sym> = t640;

    // 0x181000758: adc edx, 0
    *(bytes<0>*)<sym> = t641;

    // 0x181000779: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1d3ff07094e3ecde;

    // 0x18100078e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4348dcbe5de7f6c0;

    // 0x18100079e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4348dcbe5de7f6bf;

    // 0x1810007c5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t642;
    *(uint8_t*)0x7fff001fed76 = t643;
    *(uint8_t*)0x7fff001fed75 = t644;
    *(uint8_t*)0x7fff001fed74 = t645;
    *(uint8_t*)0x7fff001fed73 = t646;
    *(uint8_t*)0x7fff001fed72 = t647;
    *(uint8_t*)0x7fff001fed71 = t648;
    *(uint64_t*)0x7fff001fed70 = v3069;

    // 0x1810007d4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t649;
    *(uint8_t*)0x7fff001fed6e = t650;
    *(uint8_t*)0x7fff001fed6d = t651;
    *(uint8_t*)0x7fff001fed6c = t652;
    *(uint8_t*)0x7fff001fed6b = t653;
    *(uint8_t*)0x7fff001fed6a = t654;
    *(uint8_t*)0x7fff001fed69 = t655;
    *(uint64_t*)0x7fff001fed68 = v3082;

    // 0x1810007f3: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t656;
    *(uint8_t*)0x7fff001fed66 = t657;
    *(uint8_t*)0x7fff001fed65 = t658;
    *(uint8_t*)0x7fff001fed64 = t659;
    *(uint8_t*)0x7fff001fed63 = t660;
    *(uint8_t*)0x7fff001fed62 = t661;
    *(uint8_t*)0x7fff001fed61 = t662;
    *(uint64_t*)0x7fff001fed60 = v3099;

    // 0x181000802: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t663;
    *(uint8_t*)0x7fff001fee26 = t664;
    *(uint8_t*)0x7fff001fee25 = t665;
    *(uint8_t*)0x7fff001fee24 = t666;
    *(uint8_t*)0x7fff001fee23 = t667;
    *(uint8_t*)0x7fff001fee22 = t668;
    *(uint8_t*)0x7fff001fee21 = t669;
    *(uint64_t*)0x7fff001fee20 = v3112;

    // 0x18100080e: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t670;
    *(uint8_t*)0x7fff001fed5e = t671;
    *(uint8_t*)0x7fff001fed5d = t672;
    *(uint8_t*)0x7fff001fed5c = t673;
    *(uint8_t*)0x7fff001fed5b = t674;
    *(uint8_t*)0x7fff001fed5a = t675;
    *(uint8_t*)0x7fff001fed59 = t676;
    *(uint64_t*)0x7fff001fed58 = v3125;

    // 0x18100081d: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3138;

    // 0x181000829: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v3151;

    // 0x181000864: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3217;

    // 0x18100088b: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3164;

    // 0x1810008c8: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3342;

    // 0x1810009ca: cmp r10, rcx
    *(bytes<0>*)<sym> = t677;

    // 0x1810009fc: and edx, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x181000a70: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3834;

    // 0x181000a8e: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3874;

    // 0x181000a9a: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3894;

    // 0x181000ac5: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3794;

    // 0x181000aff: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4022;

    // 0x181000b34: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4086;

    // 0x181000b42: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4115;

    // 0x181000c1a: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x181000c32: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4396;

    // 0x181000c7d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x81d210ab9056207b;

    // 0x181000cb2: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v4550;

    // 0x181000cc9: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t679;
    *(uint8_t*)0x7fff001fedd6 = t680;
    *(uint8_t*)0x7fff001fedd5 = t681;
    *(uint8_t*)0x7fff001fedd4 = t682;
    *(uint8_t*)0x7fff001fedd3 = t683;
    *(uint8_t*)0x7fff001fedd2 = t684;
    *(uint8_t*)0x7fff001fedd1 = t685;
    *(uint64_t*)0x7fff001fedd0 = v4394;

    // 0x181000cee: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf17d1e6dbe75e808;

    // 0x181000cf4: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2859;

    // 0x181000dfd: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4951;

    // 0x181000e43: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001fed4f = t686;
    *(uint8_t*)0x7fff001fed4e = t687;
    *(uint8_t*)0x7fff001fed4d = t688;
    *(uint8_t*)0x7fff001fed4c = t689;
    *(uint8_t*)0x7fff001fed4b = t690;
    *(uint8_t*)0x7fff001fed4a = t691;
    *(uint8_t*)0x7fff001fed49 = t692;
    *(uint64_t*)0x7fff001fed48 = v5024;

    // 0x181000e89: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5039;

    // 0x181000e90: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t693;
    *(uint8_t*)0x7fff001fee26 = t694;
    *(uint8_t*)0x7fff001fee25 = t695;
    *(uint8_t*)0x7fff001fee24 = t696;
    *(uint8_t*)0x7fff001fee23 = t697;
    *(uint8_t*)0x7fff001fee22 = t698;
    *(uint8_t*)0x7fff001fee21 = t699;
    *(uint64_t*)0x7fff001fee20 = v5149;

    // 0x181000efe: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5271;

    // 0x181000f7a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t700;
    *(uint8_t*)0x7fff001fee46 = t701;
    *(uint8_t*)0x7fff001fee45 = t702;
    *(uint8_t*)0x7fff001fee44 = t703;
    *(uint8_t*)0x7fff001fee43 = t704;
    *(uint8_t*)0x7fff001fee42 = t705;
    *(uint8_t*)0x7fff001fee41 = t706;
    *(uint64_t*)0x7fff001fee40 = v5395;

    // 0x181000f7e: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t707;
    *(uint8_t*)0x7fff001fee7e = t708;
    *(uint8_t*)0x7fff001fee7d = t709;
    *(uint8_t*)0x7fff001fee7c = t710;
    *(uint8_t*)0x7fff001fee7b = t711;
    *(uint8_t*)0x7fff001fee7a = t712;
    *(uint8_t*)0x7fff001fee79 = t713;
    *(uint64_t*)0x7fff001fee78 = v5319;

    // 0x181000fa8: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t714;
    *(uint8_t*)0x7fff001feebe = t715;
    *(uint8_t*)0x7fff001feebd = t716;
    *(uint8_t*)0x7fff001feebc = t717;
    *(uint8_t*)0x7fff001feebb = t718;
    *(uint8_t*)0x7fff001feeba = t719;
    *(uint8_t*)0x7fff001feeb9 = t720;
    *(uint64_t*)0x7fff001feeb8 = v5458;

    // 0x181000fbe: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t721;
    *(uint8_t*)0x7fff001feec6 = t722;
    *(uint8_t*)0x7fff001feec5 = t723;
    *(uint8_t*)0x7fff001feec4 = t724;
    *(uint8_t*)0x7fff001feec3 = t725;
    *(uint8_t*)0x7fff001feec2 = t726;
    *(uint8_t*)0x7fff001feec1 = t727;
    *(uint64_t*)0x7fff001feec0 = v5491;

    // 0x181000fe7: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t728;
    *(uint8_t*)0x7fff001feee6 = t729;
    *(uint8_t*)0x7fff001feee5 = t730;
    *(uint8_t*)0x7fff001feee4 = t731;
    *(uint8_t*)0x7fff001feee3 = t732;
    *(uint8_t*)0x7fff001feee2 = t733;
    *(uint8_t*)0x7fff001feee1 = t734;
    *(uint64_t*)0x7fff001feee0 = v5542;

    // 0x181001007: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t735;
    *(uint8_t*)0x7fff001fef0e = t736;
    *(uint8_t*)0x7fff001fef0d = t737;
    *(uint8_t*)0x7fff001fef0c = t738;
    *(uint8_t*)0x7fff001fef0b = t739;
    *(uint8_t*)0x7fff001fef0a = t740;
    *(uint8_t*)0x7fff001fef09 = t741;
    *(uint64_t*)0x7fff001fef08 = v5577;

    // 0x181001035: mov qword ptr [r12 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t742;
    *(uint8_t*)0x7fff001fef7e = t743;
    *(uint8_t*)0x7fff001fef7d = t744;
    *(uint8_t*)0x7fff001fef7c = t745;
    *(uint8_t*)0x7fff001fef7b = t746;
    *(uint8_t*)0x7fff001fef7a = t747;
    *(uint8_t*)0x7fff001fef79 = t748;
    *(uint64_t*)0x7fff001fef78 = v5614;

    // 0x181001052: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v5645;

    // 0x1810010d3: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t749;
    *(uint8_t*)0x7fff001fefde = t750;
    *(uint8_t*)0x7fff001fefdd = t751;
    *(uint8_t*)0x7fff001fefdc = t752;
    *(uint8_t*)0x7fff001fefdb = t753;
    *(uint8_t*)0x7fff001fefda = t754;
    *(uint8_t*)0x7fff001fefd9 = t755;
    *(uint64_t*)0x7fff001fefd8 = v5795;

    // 0x18100110d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5860;

    // 0x1803dc490: lock dec dword ptr [rax]
    *(uint8_t*)0xf = 0xff;
    *(uint8_t*)0xe = 0xff;
    *(uint8_t*)0xd = 0xff;
    *(uint8_t*)0xc = 0xff;
    *(uint32_t*)0xc = 0xffffffff;

    // 0x1803dc495: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6077;

    // 0x1816ca12a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t756;
    *(uint8_t*)0x7fff001fee46 = t757;
    *(uint8_t*)0x7fff001fee45 = t758;
    *(uint8_t*)0x7fff001fee44 = t759;
    *(uint8_t*)0x7fff001fee43 = t760;
    *(uint8_t*)0x7fff001fee42 = t761;
    *(uint8_t*)0x7fff001fee41 = t762;
    *(uint64_t*)0x7fff001fee40 = v6097;

    // 0x1816ca13b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t763;
    *(uint8_t*)0x7fff001fefe6 = t764;
    *(uint8_t*)0x7fff001fefe5 = t765;
    *(uint8_t*)0x7fff001fefe4 = t766;
    *(uint8_t*)0x7fff001fefe3 = t767;
    *(uint8_t*)0x7fff001fefe2 = t768;
    *(uint8_t*)0x7fff001fefe1 = t769;
    *(uint64_t*)0x7fff001fefe0 = v6118;

    // 0x18175d05d: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x40;
    *(uint8_t*)0x7fff001fee31 = 0x7b;
    *(uint64_t*)0x7fff001fee30 = v6049;

    // 0x18175d07c: cmp rbx, rax
    *(bytes<0>*)<sym> = t770;

    // 0x18175d085: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6198;

    // 0x18175d091: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t771;
    *(uint8_t*)0x7fff001fed0e = t772;
    *(uint8_t*)0x7fff001fed0d = t773;
    *(uint8_t*)0x7fff001fed0c = t774;
    *(uint8_t*)0x7fff001fed0b = t775;
    *(uint8_t*)0x7fff001fed0a = t776;
    *(uint8_t*)0x7fff001fed09 = t777;
    *(uint64_t*)0x7fff001fed08 = v6213;

    // 0x18175d0af: mov edx, r8d
    *(bytes<0>*)<sym> = t778;

    // 0x18175d0b2: and edx, eax
    *(bytes<0>*)<sym> = t779;

    // 0x18175d0b9: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t780;
    *(uint8_t*)0x7fff001fed16 = t781;
    *(uint8_t*)0x7fff001fed15 = t782;
    *(uint8_t*)0x7fff001fed14 = t783;
    *(uint8_t*)0x7fff001fed13 = t784;
    *(uint8_t*)0x7fff001fed12 = t785;
    *(uint8_t*)0x7fff001fed11 = t786;
    *(uint64_t*)0x7fff001fed10 = v6240;

    // 0x18175d0c0: shl edx, 4
    *(bytes<0>*)<sym> = t787;

    // 0x18175d0ca: and ecx, 0x1ffff
    *(bytes<0>*)<sym> = t788;

    // 0x18175d0d0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t789;
    *(uint8_t*)0x7fff001fed26 = t790;
    *(uint8_t*)0x7fff001fed25 = t791;
    *(uint8_t*)0x7fff001fed24 = t792;
    *(uint8_t*)0x7fff001fed23 = t793;
    *(uint8_t*)0x7fff001fed22 = t794;
    *(uint8_t*)0x7fff001fed21 = t795;
    *(uint64_t*)0x7fff001fed20 = v6278;

    // 0x18175d0e1: shr ecx, 0xd
    *(bytes<0>*)<sym> = t796;

    // 0x18175d0e8: and edi, r8d
    *(bytes<0>*)<sym> = t797;

    // 0x18175d0eb: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t798;
    *(uint8_t*)0x7fff001fed1e = t799;
    *(uint8_t*)0x7fff001fed1d = t800;
    *(uint8_t*)0x7fff001fed1c = t801;
    *(uint8_t*)0x7fff001fed1b = t802;
    *(uint8_t*)0x7fff001fed1a = t803;
    *(uint8_t*)0x7fff001fed19 = t804;
    *(uint64_t*)0x7fff001fed18 = v6328;

    // 0x18175d0f4: shl esi, 4
    *(bytes<0>*)<sym> = t805;

    // 0x18175d0f7: or esi, ecx
    *(bytes<0>*)<sym> = t806;

    // 0x18175d0f9: shr r8d, 0x11
    *(bytes<0>*)<sym> = t807;

    // 0x18175d0fd: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t808;
    *(uint8_t*)0x7fff001fed2e = t809;
    *(uint8_t*)0x7fff001fed2d = t810;
    *(uint8_t*)0x7fff001fed2c = t811;
    *(uint8_t*)0x7fff001fed2b = t812;
    *(uint8_t*)0x7fff001fed2a = t813;
    *(uint8_t*)0x7fff001fed29 = t814;
    *(uint64_t*)0x7fff001fed28 = v6365;

    // 0x18175d136: cmp rdx, r8
    *(bytes<0>*)<sym> = t815;

    // 0x18175d141: add r14d, edi
    *(bytes<0>*)<sym> = t816;

    // 0x18175d155: add esi, edx
    *(bytes<0>*)<sym> = t817;

    // 0x18175d17e: cmp rax, r15
    *(bytes<0>*)<sym> = t818;

    // 0x18175d184: cmp r10, r15
    *(bytes<0>*)<sym> = t819;

    // 0x18175d187: adc edx, esi
    *(bytes<0>*)<sym> = t820;

    // 0x18175d1cf: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x2;

    // 0x18175d1e3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t821;
    *(uint8_t*)0x7fff001fed46 = t822;
    *(uint8_t*)0x7fff001fed45 = t823;
    *(uint8_t*)0x7fff001fed44 = t824;
    *(uint8_t*)0x7fff001fed43 = t825;
    *(uint8_t*)0x7fff001fed42 = t826;
    *(uint8_t*)0x7fff001fed41 = t827;
    *(uint64_t*)0x7fff001fed40 = v6653;

    // 0x18175d1fb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t828;
    *(uint8_t*)0x7fff001fed3e = t829;
    *(uint8_t*)0x7fff001fed3d = t830;
    *(uint8_t*)0x7fff001fed3c = t831;
    *(uint8_t*)0x7fff001fed3b = t832;
    *(uint8_t*)0x7fff001fed3a = t833;
    *(uint8_t*)0x7fff001fed39 = t834;
    *(uint64_t*)0x7fff001fed38 = v6678;

    // 0x18175d20c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t835;
    *(uint8_t*)0x7fff001fed4e = t836;
    *(uint8_t*)0x7fff001fed4d = t837;
    *(uint8_t*)0x7fff001fed4c = t838;
    *(uint8_t*)0x7fff001fed4b = t839;
    *(uint8_t*)0x7fff001fed4a = t840;
    *(uint8_t*)0x7fff001fed49 = t841;
    *(uint64_t*)0x7fff001fed48 = v6699;

    // 0x18175d22d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v6734;

    // 0x18175d23b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t842;
    *(uint8_t*)0x7fff001fee0e = t843;
    *(uint8_t*)0x7fff001fee0d = t844;
    *(uint8_t*)0x7fff001fee0c = t845;
    *(uint8_t*)0x7fff001fee0b = t846;
    *(uint8_t*)0x7fff001fee0a = t847;
    *(uint8_t*)0x7fff001fee09 = t848;
    *(uint64_t*)0x7fff001fee08 = v6753;

    // 0x18175d257: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t849;
    *(uint8_t*)0x7fff001fee06 = t850;
    *(uint8_t*)0x7fff001fee05 = t851;
    *(uint8_t*)0x7fff001fee04 = t852;
    *(uint8_t*)0x7fff001fee03 = t853;
    *(uint8_t*)0x7fff001fee02 = t854;
    *(uint8_t*)0x7fff001fee01 = t855;
    *(uint64_t*)0x7fff001fee00 = v6179;

    // 0x18175d25b: cmp rbx, rdx
    *(bytes<0>*)<sym> = t856;

    // 0x18175d25e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t857;
    *(uint8_t*)0x7fff001fee2f = t857;

    // 0x18175d26e: cmp rbx, rdx
    *(bytes<0>*)<sym> = t858;

    // 0x18175d277: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6822;

    // 0x18175d27b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t859;
    *(uint8_t*)0x7fff001fed5e = t860;
    *(uint8_t*)0x7fff001fed5d = t861;
    *(uint8_t*)0x7fff001fed5c = t862;
    *(uint8_t*)0x7fff001fed5b = t863;
    *(uint8_t*)0x7fff001fed5a = t864;
    *(uint8_t*)0x7fff001fed59 = t865;
    *(uint64_t*)0x7fff001fed58 = v6497;

    // 0x18175d2af: cmp r13, r15
    *(bytes<0>*)<sym> = t866;

    // 0x18175d2b5: cmp r14, r15
    *(bytes<0>*)<sym> = t867;

    // 0x18175d2b8: adc eax, esi
    *(bytes<0>*)<sym> = t868;

    // 0x18175d3b5: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6642;

    // 0x18175d3bd: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7241;

    // 0x18175d3c8: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t869;
    *(uint8_t*)0x7fff001fed56 = t870;
    *(uint8_t*)0x7fff001fed55 = t871;
    *(uint8_t*)0x7fff001fed54 = t872;
    *(uint8_t*)0x7fff001fed53 = t873;
    *(uint8_t*)0x7fff001fed52 = t874;
    *(uint8_t*)0x7fff001fed51 = t875;
    *(uint64_t*)0x7fff001fed50 = v7260;

    // 0x18175d424: cmp rsi, rax
    *(bytes<0>*)<sym> = t876;

    // 0x18175d427: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v6638;

    // 0x18175d431: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t877;
    *(uint8_t*)0x7fff001fedde = t878;
    *(uint8_t*)0x7fff001feddd = t879;
    *(uint8_t*)0x7fff001feddc = t880;
    *(uint8_t*)0x7fff001feddb = t881;
    *(uint8_t*)0x7fff001fedda = t882;
    *(uint8_t*)0x7fff001fedd9 = t883;
    *(uint64_t*)0x7fff001fedd8 = v7398;

    // 0x18175d439: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t884;
    *(uint8_t*)0x7fff001feda6 = t885;
    *(uint8_t*)0x7fff001feda5 = t886;
    *(uint8_t*)0x7fff001feda4 = t887;
    *(uint8_t*)0x7fff001feda3 = t888;
    *(uint8_t*)0x7fff001feda2 = t889;
    *(uint8_t*)0x7fff001feda1 = t890;
    *(uint64_t*)0x7fff001feda0 = v7411;

    // 0x18175d444: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t891;
    *(uint8_t*)0x7fff001fed96 = t892;
    *(uint8_t*)0x7fff001fed95 = t893;
    *(uint8_t*)0x7fff001fed94 = t894;
    *(uint8_t*)0x7fff001fed93 = t895;
    *(uint8_t*)0x7fff001fed92 = t896;
    *(uint8_t*)0x7fff001fed91 = t897;
    *(uint64_t*)0x7fff001fed90 = v7424;

    // 0x18175d452: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t898;
    *(uint8_t*)0x7fff001fed8e = t899;
    *(uint8_t*)0x7fff001fed8d = t900;
    *(uint8_t*)0x7fff001fed8c = t901;
    *(uint8_t*)0x7fff001fed8b = t902;
    *(uint8_t*)0x7fff001fed8a = t903;
    *(uint8_t*)0x7fff001fed89 = t904;
    *(uint64_t*)0x7fff001fed88 = v7437;

    // 0x18175d460: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t905;
    *(uint8_t*)0x7fff001fed86 = t906;
    *(uint8_t*)0x7fff001fed85 = t907;
    *(uint8_t*)0x7fff001fed84 = t908;
    *(uint8_t*)0x7fff001fed83 = t909;
    *(uint8_t*)0x7fff001fed82 = t910;
    *(uint8_t*)0x7fff001fed81 = t911;
    *(uint64_t*)0x7fff001fed80 = v7450;

    // 0x18175d46e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t912;
    *(uint8_t*)0x7fff001fed76 = t913;
    *(uint8_t*)0x7fff001fed75 = t914;
    *(uint8_t*)0x7fff001fed74 = t915;
    *(uint8_t*)0x7fff001fed73 = t916;
    *(uint8_t*)0x7fff001fed72 = t917;
    *(uint8_t*)0x7fff001fed71 = t918;
    *(uint64_t*)0x7fff001fed70 = v7463;

    // 0x18175d47c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v7476;

    // 0x18175d48a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7489;

    // 0x18175d49c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7504;

    // 0x18175d4d2: and edi, r13d
    *(bytes<0>*)<sym> = t919;

    // 0x18175d4d8: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t920;
    *(uint8_t*)0x7fff001fede6 = t921;
    *(uint8_t*)0x7fff001fede5 = t922;
    *(uint8_t*)0x7fff001fede4 = t923;
    *(uint8_t*)0x7fff001fede3 = t924;
    *(uint8_t*)0x7fff001fede2 = t925;
    *(uint8_t*)0x7fff001fede1 = t926;
    *(uint64_t*)0x7fff001fede0 = v7564;

    // 0x18175d562: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t927;
    *(uint8_t*)0x7fff001fedb6 = t928;
    *(uint8_t*)0x7fff001fedb5 = t929;
    *(uint8_t*)0x7fff001fedb4 = t930;
    *(uint8_t*)0x7fff001fedb3 = t931;
    *(uint8_t*)0x7fff001fedb2 = t932;
    *(uint8_t*)0x7fff001fedb1 = t933;
    *(uint64_t*)0x7fff001fedb0 = v7731;

    // 0x18175d56a: mov edx, r15d
    *(bytes<0>*)<sym> = t934;

    // 0x18175d584: movzx edx, dl
    *(bytes<0>*)<sym> = t935;
    *(bytes<0>*)<sym> = t936;

    // 0x18175d587: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t937;
    *(uint8_t*)0x7fff001fedee = t938;
    *(uint8_t*)0x7fff001feded = t939;
    *(uint8_t*)0x7fff001fedec = t940;
    *(uint8_t*)0x7fff001fedeb = t941;
    *(uint8_t*)0x7fff001fedea = t942;
    *(uint8_t*)0x7fff001fede9 = t943;
    *(uint64_t*)0x7fff001fede8 = v7780;

    // 0x18175d5a2: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7657;

    // 0x18175d5d8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9b2b65bced35792;

    // 0x18175d5eb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7898;

    // 0x18175d621: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t944;
    *(uint8_t*)0x7fff001fedce = t945;
    *(uint8_t*)0x7fff001fedcd = t946;
    *(uint8_t*)0x7fff001fedcc = t947;
    *(uint8_t*)0x7fff001fedcb = t948;
    *(uint8_t*)0x7fff001fedca = t949;
    *(uint8_t*)0x7fff001fedc9 = t950;
    *(uint64_t*)0x7fff001fedc8 = v7793;

    // 0x18175d648: movzx eax, cl
    *(bytes<0>*)<sym> = t951;
    *(bytes<0>*)<sym> = t952;

    // 0x18175d64b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t953;
    *(uint8_t*)0x7fff001fee16 = t954;
    *(uint8_t*)0x7fff001fee15 = t955;
    *(uint8_t*)0x7fff001fee14 = t956;
    *(uint8_t*)0x7fff001fee13 = t957;
    *(uint8_t*)0x7fff001fee12 = t958;
    *(uint8_t*)0x7fff001fee11 = t959;
    *(uint64_t*)0x7fff001fee10 = v8046;

    // 0x18175d75a: mov edx, esi
    *(bytes<0>*)<sym> = t960;

    // 0x18175d75f: movzx r12d, dl
    *(bytes<0>*)<sym> = t961;
    *(bytes<0>*)<sym> = t962;

    // 0x18175d767: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t963;
    *(uint8_t*)0x7fff001fedc6 = t964;
    *(uint8_t*)0x7fff001fedc5 = t965;
    *(uint8_t*)0x7fff001fedc4 = t966;
    *(uint8_t*)0x7fff001fedc3 = t967;
    *(uint8_t*)0x7fff001fedc2 = t968;
    *(uint8_t*)0x7fff001fedc1 = t969;
    *(uint64_t*)0x7fff001fedc0 = v8366;

    // 0x18175d776: and eax, esi
    *(bytes<0>*)<sym> = t970;

    // 0x18175d778: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t971;
    *(uint8_t*)0x7fff001fee1e = t972;
    *(uint8_t*)0x7fff001fee1d = t973;
    *(uint8_t*)0x7fff001fee1c = t974;
    *(uint8_t*)0x7fff001fee1b = t975;
    *(uint8_t*)0x7fff001fee1a = t976;
    *(uint8_t*)0x7fff001fee19 = t977;
    *(uint64_t*)0x7fff001fee18 = v8395;

    // 0x18175d7d5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t978;
    *(uint8_t*)0x7fff001fedd6 = t979;
    *(uint8_t*)0x7fff001fedd5 = t980;
    *(uint8_t*)0x7fff001fedd4 = t981;
    *(uint8_t*)0x7fff001fedd3 = t982;
    *(uint8_t*)0x7fff001fedd2 = t983;
    *(uint8_t*)0x7fff001fedd1 = t984;
    *(uint64_t*)0x7fff001fedd0 = v8500;

    // 0x18175d7ed: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t985;
    *(uint8_t*)0x7fff001fee0e = t986;
    *(uint8_t*)0x7fff001fee0d = t987;
    *(uint8_t*)0x7fff001fee0c = t988;
    *(uint8_t*)0x7fff001fee0b = t989;
    *(uint8_t*)0x7fff001fee0a = t990;
    *(uint8_t*)0x7fff001fee09 = t991;
    *(uint64_t*)0x7fff001fee08 = v8532;

    // 0x18175d83d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t992;
    *(uint8_t*)0x7fff001fee26 = t993;
    *(uint8_t*)0x7fff001fee25 = t994;
    *(uint8_t*)0x7fff001fee24 = t995;
    *(uint8_t*)0x7fff001fee23 = t996;
    *(uint8_t*)0x7fff001fee22 = t997;
    *(uint8_t*)0x7fff001fee21 = t998;
    *(uint64_t*)0x7fff001fee20 = v8666;

    // 0x18175d89f: movzx ebx, al
    *(bytes<0>*)<sym> = t999;
    *(bytes<0>*)<sym> = t1000;

    // 0x18175d8a2: and ebx, r8d
    *(bytes<0>*)<sym> = t1001;

    // 0x18175d8ec: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t1002;
    *(uint8_t*)0x7fff001fee46 = t1003;
    *(uint8_t*)0x7fff001fee45 = t1004;
    *(uint8_t*)0x7fff001fee44 = t1005;
    *(uint8_t*)0x7fff001fee43 = t1006;
    *(uint8_t*)0x7fff001fee42 = t1007;
    *(uint8_t*)0x7fff001fee41 = t1008;
    *(uint64_t*)0x7fff001fee40 = v8855;

    // 0x18175d8f0: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t1009;
    *(uint8_t*)0x7fff001fee7e = t1010;
    *(uint8_t*)0x7fff001fee7d = t1011;
    *(uint8_t*)0x7fff001fee7c = t1012;
    *(uint8_t*)0x7fff001fee7b = t1013;
    *(uint8_t*)0x7fff001fee7a = t1014;
    *(uint8_t*)0x7fff001fee79 = t1015;
    *(uint64_t*)0x7fff001fee78 = v8845;

    // 0x18175d944: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t1016;
    *(uint8_t*)0x7fff001feebe = t1017;
    *(uint8_t*)0x7fff001feebd = t1018;
    *(uint8_t*)0x7fff001feebc = t1019;
    *(uint8_t*)0x7fff001feebb = t1020;
    *(uint8_t*)0x7fff001feeba = t1021;
    *(uint8_t*)0x7fff001feeb9 = t1022;
    *(uint64_t*)0x7fff001feeb8 = v8987;

    // 0x18175d9a0: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t1023;
    *(uint8_t*)0x7fff001feec6 = t1024;
    *(uint8_t*)0x7fff001feec5 = t1025;
    *(uint8_t*)0x7fff001feec4 = t1026;
    *(uint8_t*)0x7fff001feec3 = t1027;
    *(uint8_t*)0x7fff001feec2 = t1028;
    *(uint8_t*)0x7fff001feec1 = t1029;
    *(uint64_t*)0x7fff001feec0 = v9100;

    // 0x18175d9c4: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t1030;
    *(uint8_t*)0x7fff001feee6 = t1031;
    *(uint8_t*)0x7fff001feee5 = t1032;
    *(uint8_t*)0x7fff001feee4 = t1033;
    *(uint8_t*)0x7fff001feee3 = t1034;
    *(uint8_t*)0x7fff001feee2 = t1035;
    *(uint8_t*)0x7fff001feee1 = t1036;
    *(uint64_t*)0x7fff001feee0 = v9131;

    // 0x18175d9e8: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t1037;
    *(uint8_t*)0x7fff001feefe = t1038;
    *(uint8_t*)0x7fff001feefd = t1039;
    *(uint8_t*)0x7fff001feefc = t1040;
    *(uint8_t*)0x7fff001feefb = t1041;
    *(uint8_t*)0x7fff001feefa = t1042;
    *(uint8_t*)0x7fff001feef9 = t1043;
    *(uint64_t*)0x7fff001feef8 = v9162;

    // 0x18175d9f0: mov ecx, r13d
    *(bytes<0>*)<sym> = t1044;

    // 0x18175da18: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t1045;
    *(uint8_t*)0x7fff001fef0e = t1046;
    *(uint8_t*)0x7fff001fef0d = t1047;
    *(uint8_t*)0x7fff001fef0c = t1048;
    *(uint8_t*)0x7fff001fef0b = t1049;
    *(uint8_t*)0x7fff001fef0a = t1050;
    *(uint8_t*)0x7fff001fef09 = t1051;
    *(uint64_t*)0x7fff001fef08 = v9228;

    // 0x18175da3c: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1052;
    *(uint8_t*)0x7fff001fef3e = t1053;
    *(uint8_t*)0x7fff001fef3d = t1054;
    *(uint8_t*)0x7fff001fef3c = t1055;
    *(uint8_t*)0x7fff001fef3b = t1056;
    *(uint8_t*)0x7fff001fef3a = t1057;
    *(uint8_t*)0x7fff001fef39 = t1058;
    *(uint64_t*)0x7fff001fef38 = v9259;

    // 0x18175da48: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t1059;
    *(uint8_t*)0x7fff001fef7e = t1060;
    *(uint8_t*)0x7fff001fef7d = t1061;
    *(uint8_t*)0x7fff001fef7c = t1062;
    *(uint8_t*)0x7fff001fef7b = t1063;
    *(uint8_t*)0x7fff001fef7a = t1064;
    *(uint8_t*)0x7fff001fef79 = t1065;
    *(uint64_t*)0x7fff001fef78 = v9278;

    // 0x18175da50: and ebx, 1
    *(bytes<0>*)<sym> = t1066;

    // 0x18175da71: shr ecx, 0x10
    *(bytes<0>*)<sym> = t1067;

    // 0x18175da7b: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t1068;

    // 0x18175da85: shl edx, 0x12
    *(bytes<0>*)<sym> = t1069;

    // 0x18175da88: or edx, ecx
    *(bytes<0>*)<sym> = t1070;

    // 0x18175da91: add ecx, ecx
    *(bytes<0>*)<sym> = t1071;

    // 0x18175daaa: cmp rcx, r8
    *(bytes<0>*)<sym> = t1072;

    // 0x18175daad: adc edx, 0
    *(bytes<0>*)<sym> = t1073;

    // 0x18175dac7: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1074;
    *(uint8_t*)0x7fff001fefb6 = t1075;
    *(uint8_t*)0x7fff001fefb5 = t1076;
    *(uint8_t*)0x7fff001fefb4 = t1077;
    *(uint8_t*)0x7fff001fefb3 = t1078;
    *(uint8_t*)0x7fff001fefb2 = t1079;
    *(uint8_t*)0x7fff001fefb1 = t1080;
    *(uint64_t*)0x7fff001fefb0 = v9453;

    // 0x18175daeb: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t1081;
    *(uint8_t*)0x7fff001fefbe = t1082;
    *(uint8_t*)0x7fff001fefbd = t1083;
    *(uint8_t*)0x7fff001fefbc = t1084;
    *(uint8_t*)0x7fff001fefbb = t1085;
    *(uint8_t*)0x7fff001fefba = t1086;
    *(uint8_t*)0x7fff001fefb9 = t1087;
    *(uint64_t*)0x7fff001fefb8 = v9484;

    // 0x18175db31: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1088;
    *(uint8_t*)0x7fff001fefde = t1089;
    *(uint8_t*)0x7fff001fefdd = t1090;
    *(uint8_t*)0x7fff001fefdc = t1091;
    *(uint8_t*)0x7fff001fefdb = t1092;
    *(uint8_t*)0x7fff001fefda = t1093;
    *(uint8_t*)0x7fff001fefd9 = t1094;
    *(uint64_t*)0x7fff001fefd8 = v9547;

    // 0x18175db6e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1095;
    *(uint8_t*)0x7fff001fefe6 = t1096;
    *(uint8_t*)0x7fff001fefe5 = t1097;
    *(uint8_t*)0x7fff001fefe4 = t1098;
    *(uint8_t*)0x7fff001fefe3 = t1099;
    *(uint8_t*)0x7fff001fefe2 = t1100;
    *(uint8_t*)0x7fff001fefe1 = t1101;
    *(uint64_t*)0x7fff001fefe0 = v9612;

    // 0x1803ad587: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x1803ad58c;

    // 0x1803ad594: call 0x180097f80
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x1803ad599;

    // 0x180097f80: push r15
    *(uint8_t*)0x7fff001feff7 = t1102;
    *(uint8_t*)0x7fff001feff6 = t1103;
    *(uint8_t*)0x7fff001feff5 = t1104;
    *(uint8_t*)0x7fff001feff4 = t1105;
    *(uint8_t*)0x7fff001feff3 = t1106;
    *(uint8_t*)0x7fff001feff2 = t1107;
    *(uint8_t*)0x7fff001feff1 = t1108;
    *(uint64_t*)0x7fff001feff0 = v9869;

    // 0x180097f82: push r14
    *(uint8_t*)0x7fff001fefef = t1109;
    *(uint8_t*)0x7fff001fefee = t1110;
    *(uint8_t*)0x7fff001fefed = t1111;
    *(uint8_t*)0x7fff001fefec = t1112;
    *(uint8_t*)0x7fff001fefeb = t1113;
    *(uint8_t*)0x7fff001fefea = t1114;
    *(uint8_t*)0x7fff001fefe9 = t1115;
    *(uint64_t*)0x7fff001fefe8 = v9873;

    // 0x180097f84: push r13
    *(uint8_t*)0x7fff001fefe7 = t1116;
    *(uint8_t*)0x7fff001fefe6 = t1117;
    *(uint8_t*)0x7fff001fefe5 = t1118;
    *(uint8_t*)0x7fff001fefe4 = t1119;
    *(uint8_t*)0x7fff001fefe3 = t1120;
    *(uint8_t*)0x7fff001fefe2 = t1121;
    *(uint8_t*)0x7fff001fefe1 = t1122;
    *(uint64_t*)0x7fff001fefe0 = v9893;

    // 0x180097f86: push r12
    *(uint8_t*)0x7fff001fefdf = t1123;
    *(uint8_t*)0x7fff001fefde = t1124;
    *(uint8_t*)0x7fff001fefdd = t1125;
    *(uint8_t*)0x7fff001fefdc = t1126;
    *(uint8_t*)0x7fff001fefdb = t1127;
    *(uint8_t*)0x7fff001fefda = t1128;
    *(uint8_t*)0x7fff001fefd9 = t1129;
    *(uint64_t*)0x7fff001fefd8 = v9883;

    // 0x180097f88: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1130;
    *(uint8_t*)0x7fff001fefd6 = t1131;
    *(uint8_t*)0x7fff001fefd5 = t1132;
    *(uint8_t*)0x7fff001fefd4 = t1133;
    *(uint8_t*)0x7fff001fefd3 = t1134;
    *(uint8_t*)0x7fff001fefd2 = t1135;
    *(uint8_t*)0x7fff001fefd1 = t1136;
    *(uint64_t*)0x7fff001fefd0 = v9889;

    // 0x180097f89: push rdi
    *(uint8_t*)0x7fff001fefcf = t1137;
    *(uint8_t*)0x7fff001fefce = t1138;
    *(uint8_t*)0x7fff001fefcd = t1139;
    *(uint8_t*)0x7fff001fefcc = t1140;
    *(uint8_t*)0x7fff001fefcb = t1141;
    *(uint8_t*)0x7fff001fefca = t1142;
    *(uint8_t*)0x7fff001fefc9 = t1143;
    *(uint64_t*)0x7fff001fefc8 = v9847;

    // 0x180097f8a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1144;
    *(uint8_t*)0x7fff001fefc6 = t1145;
    *(uint8_t*)0x7fff001fefc5 = t1146;
    *(uint8_t*)0x7fff001fefc4 = t1147;
    *(uint8_t*)0x7fff001fefc3 = t1148;
    *(uint8_t*)0x7fff001fefc2 = t1149;
    *(uint8_t*)0x7fff001fefc1 = t1150;
    *(uint64_t*)0x7fff001fefc0 = v9903;

    // 0x180097f8b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1151;
    *(uint8_t*)0x7fff001fefbe = t1152;
    *(uint8_t*)0x7fff001fefbd = t1153;
    *(uint8_t*)0x7fff001fefbc = t1154;
    *(uint8_t*)0x7fff001fefbb = t1155;
    *(uint8_t*)0x7fff001fefba = t1156;
    *(uint8_t*)0x7fff001fefb9 = t1157;
    *(uint64_t*)0x7fff001fefb8 = v9881;

    // 0x180097f90: mov ebp, r8d
    *(bytes<0>*)<sym> = t1158;

    // 0x180097fcc: mov dword ptr [rsp + 0x2c], ebp
    *(uint8_t*)0x7fff001fef8f = t1159;
    *(uint8_t*)0x7fff001fef8e = t1160;
    *(uint8_t*)0x7fff001fef8d = t1161;
    *(uint8_t*)0x7fff001fef8c = t1162;
    *(uint32_t*)0x7fff001fef8c = v10029;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t1163;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t1164;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t1165;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t1166;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t1167;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t1168;

    // 0x180098032: movzx r8d, byte ptr [rsp + r10 + 0x2c]
    *(bytes<0>*)<sym> = t1169;

    // 0x180098048: cmp r8, rax
    *(bytes<0>*)<sym> = t1170;

    // 0x180098057: mov ecx, r12d
    *(bytes<0>*)<sym> = t1171;

    // 0x18009806a: cmp r15, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x180098094: mov dword ptr [rsp + 0x28], r9d
    *(uint8_t*)0x7fff001fef8b = t1172;
    *(uint8_t*)0x7fff001fef8a = t1173;
    *(uint8_t*)0x7fff001fef89 = t1174;
    *(uint8_t*)0x7fff001fef88 = t1175;
    *(uint32_t*)0x7fff001fef88 = t1176;

    // 0x180098099: mov qword ptr [rsp + 0x38], r13
    *(uint8_t*)0x7fff001fef9f = 0xff;
    *(uint8_t*)0x7fff001fef9e = 0xff;
    *(uint8_t*)0x7fff001fef9d = 0xff;
    *(uint8_t*)0x7fff001fef9c = 0xff;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10338;

    // 0x1800980b6: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef97 = t1177;
    *(uint8_t*)0x7fff001fef96 = t1178;
    *(uint8_t*)0x7fff001fef95 = t1179;
    *(uint8_t*)0x7fff001fef94 = t1180;
    *(uint8_t*)0x7fff001fef93 = t1181;
    *(uint8_t*)0x7fff001fef92 = t1182;
    *(uint8_t*)0x7fff001fef91 = t1183;
    *(uint64_t*)0x7fff001fef90 = v9863;

    // 0x1800980f4: call r8
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x9;
    *(uint8_t*)0x7fff001fef59 = 0x80;
    *(uint64_t*)0x7fff001fef58 = 0x1800980f7;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef57 = 0xff;
    *(uint8_t*)0x7fff001fef56 = 0xff;
    *(uint8_t*)0x7fff001fef55 = 0xff;
    *(uint8_t*)0x7fff001fef54 = 0xff;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v10342;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef4f = t1184;
    *(uint8_t*)0x7fff001fef4e = t1185;
    *(uint8_t*)0x7fff001fef4d = t1186;
    *(uint8_t*)0x7fff001fef4c = t1187;
    *(uint8_t*)0x7fff001fef4b = t1188;
    *(uint8_t*)0x7fff001fef4a = t1189;
    *(uint8_t*)0x7fff001fef49 = t1190;
    *(uint64_t*)0x7fff001fef48 = v10282;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef47 = t1191;
    *(uint8_t*)0x7fff001fef46 = t1192;
    *(uint8_t*)0x7fff001fef45 = t1193;
    *(uint8_t*)0x7fff001fef44 = t1194;
    *(uint8_t*)0x7fff001fef43 = t1195;
    *(uint8_t*)0x7fff001fef42 = t1196;
    *(uint8_t*)0x7fff001fef41 = t1197;
    *(uint64_t*)0x7fff001fef40 = v10321;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef3f = t1198;
    *(uint8_t*)0x7fff001fef3e = t1199;
    *(uint8_t*)0x7fff001fef3d = t1200;
    *(uint8_t*)0x7fff001fef3c = t1201;
    *(uint8_t*)0x7fff001fef3b = t1202;
    *(uint8_t*)0x7fff001fef3a = t1203;
    *(uint8_t*)0x7fff001fef39 = t1204;
    *(uint64_t*)0x7fff001fef38 = v10080;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef37 = t1205;
    *(uint8_t*)0x7fff001fef36 = t1206;
    *(uint8_t*)0x7fff001fef35 = t1207;
    *(uint8_t*)0x7fff001fef34 = t1208;
    *(uint8_t*)0x7fff001fef33 = t1209;
    *(uint8_t*)0x7fff001fef32 = t1210;
    *(uint8_t*)0x7fff001fef31 = t1211;
    *(uint64_t*)0x7fff001fef30 = v10132;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef2f = t1212;
    *(uint8_t*)0x7fff001fef2e = t1213;
    *(uint8_t*)0x7fff001fef2d = t1214;
    *(uint8_t*)0x7fff001fef2c = t1215;
    *(uint8_t*)0x7fff001fef2b = t1216;
    *(uint8_t*)0x7fff001fef2a = t1217;
    *(uint8_t*)0x7fff001fef29 = t1218;
    *(uint64_t*)0x7fff001fef28 = v10032;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x18;
    *(uint8_t*)0x7fff001feef9 = 0x5b;
    *(uint64_t*)0x7fff001feef8 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feef7 = t1219;
    *(uint8_t*)0x7fff001feef6 = t1220;
    *(uint8_t*)0x7fff001feef5 = t1221;
    *(uint8_t*)0x7fff001feef4 = t1222;
    *(uint8_t*)0x7fff001feef3 = t1223;
    *(uint8_t*)0x7fff001feef2 = t1224;
    *(uint8_t*)0x7fff001feef1 = t1225;
    *(uint64_t*)0x7fff001feef0 = v10527;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v10598;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001feee7 = t1226;
    *(uint8_t*)0x7fff001feee6 = t1227;
    *(uint8_t*)0x7fff001feee5 = t1228;
    *(uint8_t*)0x7fff001feee4 = t1229;
    *(uint8_t*)0x7fff001feee3 = t1230;
    *(uint8_t*)0x7fff001feee2 = t1231;
    *(uint8_t*)0x7fff001feee1 = t1232;
    *(uint64_t*)0x7fff001feee0 = v10529;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t1233;
```
