# Devirtualized pseudocode — chain bdll_1803e715f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e715f` |
| seed | `0x252268c460088561` |
| insns_emulated | `1598` |
| expected_insns | `682` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1803efbf2)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803efbf2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1401 |
| raw mem_writes | 1936 |
| stmts after lifting | 3337 |
| constant-only writes before fold | 1845 |
| constant-only writes after fold  | 1845 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 1296 |
| CSE duplicate RHS avoided | 37 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xeac
   rcx = 0x0
   rdx = 0xac818b0c411b96f0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803efbf2
```

## CSE common sub-expressions

```
    t1 = (v2917 ^ v2915)
    t2 = (v2919 * v2915)
    t3 = (v2930 >> 0x3c)
    t4 = (v2939 >> 0x20)
    t5 = (v2941 >> (zext<64>(extract<7:0>(v2932)) & 0x3f))
    t6 = (v2948 ^ v2926)
    t7 = (v2964 ^ v2962)
    t8 = (v2966 * v2962)
    t9 = (v2977 >> 0x3c)
   t10 = (v2986 >> 0x20)
   t11 = (v2988 >> (zext<64>(extract<7:0>(v2979)) & 0x3f))
   t12 = (v2955 * v2915)
   t13 = (v2995 ^ v2973)
   t14 = (v3006 * v2962)
   t15 = (v3013 ^ v3002)
   t16 = (v3026 ^ v3024)
   t17 = (v3028 * v3024)
   t18 = (v3039 >> 0x3c)
   t19 = (v3048 >> 0x20)
   t20 = (v3050 >> (zext<64>(extract<7:0>(v3041)) & 0x3f))
   t21 = (v3064 + v3017)
   t22 = (v3057 ^ v3035)
   t23 = (v3074 * v3024)
   t24 = (v3081 ^ v3002)
   t25 = (v3092 ^ v3085)
   t26 = (v3103 ^ v3101)
   t27 = (v3105 * v3101)
   t28 = (v3116 >> 0x3c)
   t29 = (v3125 >> 0x20)
   t30 = (v3127 >> (zext<64>(extract<7:0>(v3118)) & 0x3f))
   t31 = (v3134 ^ v3112)
   t32 = (v3141 * v3101)
   t33 = (v3148 ^ v3002)
   t34 = (v3159 ^ v3152)
   t35 = (v3161 | v3094)
   t36 = concat(0x0, ((v3180 == 1) ? 0x1 : 0x0))
   t37 = (v2794 ^ v3184)
   t38 = (v3186 * v3184)
   t39 = (v3197 >> 0x3c)
   t40 = (v3206 >> 0x20)
   t41 = (v3208 >> (zext<64>(extract<7:0>(v3199)) & 0x3f))
   t42 = (v3217 ^ v3193)
   t43 = (v3224 * v3184)
   t44 = (v3231 ^ v3002)
   t45 = concat(0x0, ((v3250 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3256)
   t47 = (v3257 * v3066)
   t48 = (v3279 + v3264)
   t49 = concat(extract<63:8>(v3152), 0x0)
   t50 = (v3664 ^ v2057)
   t51 = zext<?>(v3765)
   t52 = -(v4060)
   t53 = (v4081 - v4058)
   t54 = (v4083 + 0x424a1)
   t55 = (v4264 - v4058)
   t56 = (v4290 - v4099)
   t57 = (v4300 + v4292)
   t58 = (v4590 - v4393)
   t59 = (v4600 + v4592)
   t60 = (v4871 + v4592)
   t61 = (v4878 - v4623)
   t62 = (v4894 + v4886)
   t63 = (v4592 - v4910)
   t64 = (v4920 + v4912)
   t65 = (v5008 - v3264)
   t66 = (v5023 - v4393)
   t67 = (v5025 - v4623)
   t68 = (v5087 + v5079)
   t69 = (v4393 + v3281)
   t70 = (v5097 + v4910)
   t71 = (v5121 + v5113)
   t72 = (v4678 - v5154)
   t73 = (v5156 - v5145)
   t74 = (v5172 + v5164)
   t75 = (v5266 + v5274)
   t76 = (v5297 - v5154)
   t77 = (v5299 - v5288)
   t78 = (v5315 + v5307)
   t79 = (v5339 + v5325)
   t80 = (v5357 - v5355)
   t81 = (v5380 - v5355)
   t82 = (v5403 + v5395)
   t83 = (v5424 + v5420)
   t84 = (v5426 - v5420)
   t85 = (v5484 ^ v3766)
   t86 = -(v5492)
   t87 = concat(extract<63:8>(v5465), 0x1)
   t88 = concat(extract<63:8>(v5465), 0x0)
   t89 = (v5749 + v4271)
   t90 = (v5775 + v5767)
   t91 = (v5805 + v5797)
   t92 = (v5831 + v5823)
   t93 = (v6030 + v5135)
   t94 = (v6924 + v6973)
   t95 = (v6986 - v6881)
   t96 = (v6994 - v6950)
   t97 = (v7381 ^ v7379)
   t98 = (v7383 * v7379)
   t99 = (v7394 >> 0x3c)
  t100 = (v7403 >> 0x20)
  t101 = (v7405 >> (zext<64>(extract<7:0>(v7396)) & 0x3f))
  t102 = (v7412 ^ v7390)
  t103 = (v7419 * v7379)
  t104 = (v7432 ^ v7430)
  t105 = (v7434 * v7430)
  t106 = (v7445 >> 0x3c)
  t107 = (v7454 >> 0x20)
  t108 = (v7456 >> (zext<64>(extract<7:0>(v7447)) & 0x3f))
  t109 = (v7463 ^ v7441)
  t110 = (v7470 * v7430)
  t111 = (v7426 ^ v7477)
  t112 = concat(0x0, ((v7552 == 1) ? 0x1 : 0x0))
  t113 = (v7562 ^ v7560)
  t114 = (v7564 * v7560)
  t115 = (v7575 >> 0x3c)
  t116 = (v7584 >> 0x20)
  t117 = (v7586 >> (zext<64>(extract<7:0>(v7577)) & 0x3f))
  t118 = (v7593 ^ v7571)
  t119 = (v7600 * v7560)
  t120 = (v7607 ^ v7477)
  t121 = concat(0x0, ((v7644 == 1) ? 0x1 : 0x0))
  t122 = (v7663 ^ v7661)
  t123 = (v7665 * v7661)
  t124 = (v7676 >> 0x3c)
  t125 = (v7685 >> 0x20)
  t126 = (v7687 >> (zext<64>(extract<7:0>(v7678)) & 0x3f))
  t127 = (v7694 ^ v7672)
  t128 = (v7701 * v7661)
  t129 = zext<?>(v7712)
  t130 = concat(extract<63:8>(v7713), (((v7552 == 1) ? 0x1 : 0x0) & ((v7644 == 1) ? 0x1 : 0x0)))
  t131 = concat(extract<63:8>(v7713), 0x0)
  t132 = (v7708 ^ v7477)
  t133 = concat(0x0, ((v7744 == 1) ? 0x1 : 0x0))
  t134 = (v7884 * v7371)
  t135 = (v7897 ^ v7895)
  t136 = (v7901 * v7895)
  t137 = (v7912 >> 0x3c)
  t138 = (v7921 >> 0x20)
  t139 = (v7923 >> (zext<64>(extract<7:0>(v7914)) & 0x3f))
  t140 = (v7939 ^ v7937)
  t141 = (v7941 * v7937)
  t142 = (v7952 >> 0x3c)
  t143 = (v7961 >> 0x20)
  t144 = (v7963 >> (zext<64>(extract<7:0>(v7954)) & 0x3f))
  t145 = (v7930 ^ v7908)
  t146 = (v7977 * v7895)
  t147 = (v7970 ^ v7948)
  t148 = (v7988 * v7937)
  t149 = (v8001 ^ v7999)
  t150 = (v8003 * v7999)
  t151 = (v8014 >> 0x3c)
  t152 = (v8023 >> 0x20)
  t153 = (v8025 >> (zext<64>(extract<7:0>(v8016)) & 0x3f))
  t154 = (v8032 ^ v8010)
  t155 = (v8039 * v7999)
  t156 = (v7880 * v6080)
  t157 = (v8087 + v6120)
  t158 = (v8135 ^ v7984)
  t159 = (v8155 + v8137)
  t160 = (v8046 ^ v7984)
  t161 = concat(0x0, ((v8187 == 1) ? 0x1 : 0x0))
  t162 = (v8211 ^ v8198)
  t163 = (v8213 * v8198)
  t164 = (v8224 >> 0x3c)
  t165 = (v8233 >> 0x20)
  t166 = (v8235 >> (zext<64>(extract<7:0>(v8226)) & 0x3f))
  t167 = (v8242 ^ v8220)
  t168 = (v8249 * v8198)
  t169 = (v8256 ^ v7984)
  t170 = concat(extract<63:8>(v8050), ((v8275 == 1) ? 0x1 : 0x0))
  t171 = (v8285 ^ v8283)
  t172 = (v8287 * v8283)
  t173 = (v8298 >> 0x3c)
  t174 = (v8307 >> 0x20)
  t175 = (v8309 >> (zext<64>(extract<7:0>(v8300)) & 0x3f))
  t176 = (v8316 ^ v8294)
  t177 = (v8323 * v8283)
  t178 = (v8330 ^ v7984)
  t179 = zext<?>(v8341)
  t180 = concat(extract<63:8>(v8342), (((v8275 == 1) ? 0x1 : 0x0) & ((v8187 == 1) ? 0x1 : 0x0)))
  t181 = concat(0x0, ((v8366 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v8370)
  t183 = (v8382 ^ v8380)
  t184 = (v8384 * v8380)
  t185 = (v8395 >> 0x3c)
  t186 = (v8404 >> 0x20)
  t187 = (v8406 >> (zext<64>(extract<7:0>(v8397)) & 0x3f))
  t188 = (v8413 ^ v8391)
  t189 = (v8420 * v8380)
  t190 = (v8433 ^ v8431)
  t191 = (v8435 * v8431)
  t192 = (v8446 >> 0x3c)
  t193 = (v8455 >> 0x20)
  t194 = (v8457 >> (zext<64>(extract<7:0>(v8448)) & 0x3f))
  t195 = (v8464 ^ v8442)
  t196 = (v8471 * v8431)
  t197 = zext<?>(v8483)
  t198 = zext<?>(v8486)
  t199 = (v8157 * v8487)
  t200 = (v8478 ^ v8427)
  t201 = concat(extract<63:8>(v8371), ((v8524 == 0) ? 0x1 : 0x0))
  t202 = (v8534 ^ v8532)
  t203 = (v8536 * v8532)
  t204 = (v8547 >> 0x3c)
  t205 = (v8556 >> 0x20)
  t206 = (v8558 >> (zext<64>(extract<7:0>(v8549)) & 0x3f))
  t207 = (v8565 ^ v8543)
  t208 = (v8572 * v8532)
  t209 = (v8579 ^ v8427)
  t210 = concat(extract<63:8>(v7899), ((v8598 == 0) ? 0x1 : 0x0))
  t211 = (v8608 ^ v8606)
  t212 = (v8610 * v8606)
  t213 = (v8621 >> 0x3c)
  t214 = (v8630 >> 0x20)
  t215 = (v8632 >> (zext<64>(extract<7:0>(v8623)) & 0x3f))
  t216 = (v8639 ^ v8617)
  t217 = (v8646 * v8606)
  t218 = (v8653 ^ v8427)
  t219 = zext<?>(v8664)
  t220 = concat(extract<63:8>(v8665), (((v8598 == 0) ? 0x1 : 0x0) | ((v8524 == 0) ? 0x1 : 0x0)))
  t221 = concat(extract<63:8>(v8371), ((v8682 == 0) ? 0x1 : 0x0))
  t222 = zext<?>(v8691)
  t223 = (v8696 ^ v8694)
  t224 = (v8698 * v8694)
  t225 = (v8709 >> 0x3c)
  t226 = (v8718 >> 0x20)
  t227 = (v8720 >> (zext<64>(extract<7:0>(v8711)) & 0x3f))
  t228 = (v8727 ^ v8705)
  t229 = (v8734 * v8694)
  t230 = (v8747 ^ v8745)
  t231 = (v8749 * v8745)
  t232 = (v8760 >> 0x3c)
  t233 = (v8769 >> 0x20)
  t234 = (v8771 >> (zext<64>(extract<7:0>(v8762)) & 0x3f))
  t235 = (v8778 ^ v8756)
  t236 = (v8785 * v8745)
  t237 = concat(extract<63:8>(v8665), ((((v8598 == 0) ? 0x1 : 0x0) | ((v8524 == 0) ? 0x1 : 0x0)) | ((v8682 == 0) ? 0x1 : 0x0)))
  t238 = zext<?>(v8804)
  t239 = zext<?>(v8809)
  t240 = (v8828 - v8505)
  t241 = (v8830 * v8810)
  t242 = (v8792 ^ v8741)
  t243 = concat(extract<63:8>(v8842), ((v8857 == 1) ? 0x1 : 0x0))
  t244 = (v8867 ^ v8865)
  t245 = (v8869 * v8865)
  t246 = (v8880 >> 0x3c)
  t247 = (v8889 >> 0x20)
  t248 = (v8891 >> (zext<64>(extract<7:0>(v8882)) & 0x3f))
  t249 = (v8898 ^ v8876)
  t250 = (v8905 * v8865)
  t251 = (v8912 ^ v8741)
  t252 = concat(0x0, ((v8938 == 1) ? 0x1 : 0x0))
  t253 = (v8951 ^ v8949)
  t254 = (v8953 * v8949)
  t255 = (v8964 >> 0x3c)
  t256 = (v8975 >> 0x20)
  t257 = (v8977 >> (zext<64>(extract<7:0>(v8966)) & 0x3f))
  t258 = (v8984 ^ v8960)
  t259 = (v8991 * v8949)
  t260 = zext<?>(v9002)
  t261 = concat(extract<63:8>(v9003), (((v8857 == 1) ? 0x1 : 0x0) & ((v8938 == 1) ? 0x1 : 0x0)))
  t262 = concat(extract<63:8>(v9003), ((((v8857 == 1) ? 0x1 : 0x0) & ((v8938 == 1) ? 0x1 : 0x0)) & 0x1))
  t263 = (v8998 ^ v8741)
  t264 = concat(0x0, ((v9041 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v9045)
  t266 = (v8692 ^ v9055)
  t267 = (v9057 * v9055)
  t268 = (v9068 >> 0x3c)
  t269 = (v9077 >> 0x20)
  t270 = (v9079 >> (zext<64>(extract<7:0>(v9070)) & 0x3f))
  t271 = (v9086 ^ v9064)
  t272 = (v9186 * v9055)
  t273 = (v9193 ^ v8741)
  t274 = (v8838 + v8505)
  t275 = (v9223 - v9215)
  t276 = (v9233 + v9225)
  t277 = zext<?>(v9244)
  t278 = zext<?>(v9247)
  t279 = (v9235 * v9248)
  t280 = (v9266 + v9215)
  t281 = (v9358 - v9310)
  t282 = (v9329 - v9310)
  t283 = (v9372 - v9368)
  t284 = (v9390 * v7371)
  t285 = (v9398 * v9396)
  t286 = (v9404 * v7371)
  t287 = (v9410 * v9396)
  t288 = (v9416 * v7371)
  t289 = (v7371 ^ v9427)
  t290 = (v9429 * v9427)
  t291 = (v9440 >> 0x3c)
  t292 = (v9449 >> 0x20)
  t293 = (v9451 >> (zext<64>(extract<7:0>(v9442)) & 0x3f))
  t294 = (v9465 + v9380)
  t295 = (v9458 ^ v9436)
  t296 = (v9475 * v9427)
  t297 = (v9482 ^ v7477)
  t298 = (v9510 + v9310)
  t299 = (v9520 - v9310)
  t300 = (v9522 - v9368)
  t301 = (v9546 - v9512)
  t302 = (v9512 + v9104)
  t303 = (v9584 + v9576)
  t304 = (v9708 * v9710)
  t305 = (v9727 | v9388)
  t306 = (v9736 | v9718)
  t307 = (v9738 * v9710)
  t308 = (v9751 * v9745)
  t309 = (v9753 + v9712)
  t310 = (v9710 * v9749)
  t311 = (v9765 + v6973)
  t312 = (v9745 * v9777)
  t313 = (v9779 + v9769)
  t314 = (v9400 + v7899)
  t315 = (v9392 * v9824)
  t316 = (v9406 + v9826)
  t317 = (v9830 * v9725)
  t318 = (v9816 + v9838)
  t319 = (v9826 - v9838)
  t320 = (v9412 + v9850)
  t321 = (v9868 + v9850)
  t322 = (v9842 + v9884)
  t323 = (v9876 - v9884)
  t324 = (v9927 | v9934)
  t325 = (v9936 | v9729)
  t326 = (v9943 * v9952)
  t327 = zext<?>(v10026)
  t328 = concat(extract<63:8>(v10027), (((v8366 == 1) ? 0x1 : 0x0) & ((v8275 == 1) ? 0x1 : 0x0)))
  t329 = zext<?>(v10037)
  t330 = zext<?>(v10040)
  t331 = zext<?>(v10043)
  t332 = concat(extract<63:8>(v10038), ((v8524 == 0) ? 0x1 : 0x0))
  t333 = concat(extract<63:8>(v10038), (((v8524 == 0) ? 0x1 : 0x0) | ((v8682 == 0) ? 0x1 : 0x0)))
  t334 = concat(extract<63:8>(v10038), ((((v8524 == 0) ? 0x1 : 0x0) | ((v8682 == 0) ? 0x1 : 0x0)) | ((v8598 == 0) ? 0x1 : 0x0)))
  t335 = zext<?>(v10067)
  t336 = concat(extract<63:8>(v10068), (((v9041 == 1) ? 0x1 : 0x0) & ((v8857 == 1) ? 0x1 : 0x0)))
  t337 = zext<?>(v10078)
  t338 = zext<?>(v10083)
  t339 = concat(extract<63:8>(v10068), ((((v9041 == 1) ? 0x1 : 0x0) & ((v8857 == 1) ? 0x1 : 0x0)) & 0x1))
  t340 = zext<?>(v10099)
  t341 = zext<?>(v10102)
  t342 = zext<?>(v10105)
  t343 = concat(extract<63:8>(v10100), 0x0)
  t344 = zext<?>(v10147)
  t345 = zext<?>(v10155)
  t346 = zext<?>(v10163)
  t347 = zext<?>(v10249)
  t348 = concat(extract<63:8>(v10250), (((v7744 == 1) ? 0x1 : 0x0) & ((v7552 == 1) ? 0x1 : 0x0)))
  t349 = concat(extract<63:8>(v10250), 0x0)
  t350 = (v10433 + v8137)
  t351 = (v10435 * v9934)
  t352 = (v10449 - v10445)
  t353 = (v10451 * v10459)
  t354 = (v10461 + v10445)
  t355 = (v10465 + v10473)
  t356 = (v10477 - v10475)
  t357 = (v10479 * v10487)
  t358 = (v10493 * v10443)
  t359 = (v10443 * v10499)
  t360 = (v10501 + v10505)
  t361 = (v10505 - v10465)
  t362 = (v10515 - v10489)
  t363 = (v10531 + v10523)
  t364 = (v10541 - v10465)
  t365 = (v10543 - v10489)
  t366 = (v10557 - v10553)
  t367 = (v10573 + v10565)
  t368 = (v10489 + v10475)
  t369 = (v10583 + v10553)
  t370 = (v10599 + v10591)
  t371 = (v10636 + v9197)
  t372 = (v10663 + v10495)
  t373 = (v10665 * v10459)
  t374 = (v10495 - v10673)
  t375 = (v10685 + v10677)
  t376 = (v10687 * v10487)
  t377 = (v10677 - v10695)
  t378 = (v10707 + v10699)
  t379 = (v10699 - v10717)
  t380 = (v10729 + v10721)
  t381 = (v10751 + v10743)
  t382 = (v10765 + v10499)
  t383 = (v10507 + v10673)
  t384 = (v10785 + v10695)
  t385 = (v10793 + v10717)
  t386 = (v10833 + v10825)
  t387 = (v10835 + v9598)
  t388 = extract<63:56>(v2059)
  t389 = extract<55:48>(v2059)
  t390 = extract<47:40>(v2059)
  t391 = extract<39:32>(v2059)
  t392 = extract<31:24>(v2059)
  t393 = extract<23:16>(v2059)
  t394 = extract<15:8>(v2059)
  t395 = extract<63:56>(v2050)
  t396 = extract<55:48>(v2050)
  t397 = extract<47:40>(v2050)
  t398 = extract<39:32>(v2050)
  t399 = extract<31:24>(v2050)
  t400 = extract<23:16>(v2050)
  t401 = extract<15:8>(v2050)
  t402 = extract<63:56>(v2056)
  t403 = extract<55:48>(v2056)
  t404 = extract<47:40>(v2056)
  t405 = extract<39:32>(v2056)
  t406 = extract<31:24>(v2056)
  t407 = extract<23:16>(v2056)
  t408 = extract<15:8>(v2056)
  t409 = extract<63:56>(v2048)
  t410 = extract<55:48>(v2048)
  t411 = extract<47:40>(v2048)
  t412 = extract<39:32>(v2048)
  t413 = extract<31:24>(v2048)
  t414 = extract<23:16>(v2048)
  t415 = extract<15:8>(v2048)
  t416 = extract<63:56>(v2049)
  t417 = extract<55:48>(v2049)
  t418 = extract<47:40>(v2049)
  t419 = extract<39:32>(v2049)
  t420 = extract<31:24>(v2049)
  t421 = extract<23:16>(v2049)
  t422 = extract<15:8>(v2049)
  t423 = extract<63:56>(v2055)
  t424 = extract<55:48>(v2055)
  t425 = extract<47:40>(v2055)
  t426 = extract<39:32>(v2055)
  t427 = extract<31:24>(v2055)
  t428 = extract<23:16>(v2055)
  t429 = extract<15:8>(v2055)
  t430 = extract<63:56>(v2054)
  t431 = extract<55:48>(v2054)
  t432 = extract<47:40>(v2054)
  t433 = extract<39:32>(v2054)
  t434 = extract<31:24>(v2054)
  t435 = extract<23:16>(v2054)
  t436 = extract<15:8>(v2054)
  t437 = extract<63:56>(v2051)
  t438 = extract<55:48>(v2051)
  t439 = extract<47:40>(v2051)
  t440 = extract<39:32>(v2051)
  t441 = extract<31:24>(v2051)
  t442 = extract<23:16>(v2051)
  t443 = extract<15:8>(v2051)
  t444 = extract<63:56>(v2247)
  t445 = extract<55:48>(v2247)
  t446 = extract<47:40>(v2247)
  t447 = extract<39:32>(v2247)
  t448 = extract<31:24>(v2247)
  t449 = extract<23:16>(v2247)
  t450 = extract<15:8>(v2247)
  t451 = extract<63:56>(v2058)
  t452 = extract<55:48>(v2058)
  t453 = extract<47:40>(v2058)
  t454 = extract<39:32>(v2058)
  t455 = extract<31:24>(v2058)
  t456 = extract<23:16>(v2058)
  t457 = extract<15:8>(v2058)
  t458 = extract<63:56>(v2053)
  t459 = extract<55:48>(v2053)
  t460 = extract<47:40>(v2053)
  t461 = extract<39:32>(v2053)
  t462 = extract<31:24>(v2053)
  t463 = extract<23:16>(v2053)
  t464 = extract<15:8>(v2053)
  t465 = extract<63:56>(v2057)
  t466 = extract<55:48>(v2057)
  t467 = extract<47:40>(v2057)
  t468 = extract<39:32>(v2057)
  t469 = extract<31:24>(v2057)
  t470 = extract<23:16>(v2057)
  t471 = extract<15:8>(v2057)
  t472 = (v3235 - v3242)
  t473 = (extract<31:0>(v3254) & extract<31:0>(v3182))
  t474 = extract<63:56>(v3264)
  t475 = extract<55:48>(v3264)
  t476 = extract<47:40>(v3264)
  t477 = extract<39:32>(v3264)
  t478 = extract<31:24>(v3264)
  t479 = extract<23:16>(v3264)
  t480 = extract<15:8>(v3264)
  t481 = extract<63:56>(v3281)
  t482 = extract<55:48>(v3281)
  t483 = extract<47:40>(v3281)
  t484 = extract<39:32>(v3281)
  t485 = extract<31:24>(v3281)
  t486 = extract<23:16>(v3281)
  t487 = extract<15:8>(v3281)
  t488 = extract<63:56>(v3672)
  t489 = extract<55:48>(v3672)
  t490 = extract<47:40>(v3672)
  t491 = extract<39:32>(v3672)
  t492 = extract<31:24>(v3672)
  t493 = extract<23:16>(v3672)
  t494 = extract<15:8>(v3672)
  t495 = (0xe5037757 * extract<31:0>(v2247))
  t496 = extract<63:56>(v3766)
  t497 = extract<55:48>(v3766)
  t498 = extract<47:40>(v3766)
  t499 = extract<39:32>(v3766)
  t500 = extract<31:24>(v3765)
  t501 = extract<23:16>(v3765)
  t502 = extract<15:8>(v3765)
  t503 = extract<63:56>(v4062)
  t504 = extract<55:48>(v4062)
  t505 = extract<47:40>(v4062)
  t506 = extract<39:32>(v4062)
  t507 = extract<31:24>(v4062)
  t508 = extract<23:16>(v4062)
  t509 = extract<15:8>(v4062)
  t510 = extract<63:56>(v4271)
  t511 = extract<55:48>(v4271)
  t512 = extract<47:40>(v4271)
  t513 = extract<39:32>(v4271)
  t514 = extract<31:24>(v4271)
  t515 = extract<23:16>(v4271)
  t516 = extract<15:8>(v4271)
  t517 = extract<63:56>(v4693)
  t518 = extract<55:48>(v4693)
  t519 = extract<47:40>(v4693)
  t520 = extract<39:32>(v4693)
  t521 = extract<31:24>(v4693)
  t522 = extract<23:16>(v4693)
  t523 = extract<15:8>(v4693)
  t524 = extract<63:56>(v4706)
  t525 = extract<55:48>(v4706)
  t526 = extract<47:40>(v4706)
  t527 = extract<39:32>(v4706)
  t528 = extract<31:24>(v4706)
  t529 = extract<23:16>(v4706)
  t530 = extract<15:8>(v4706)
  t531 = extract<63:56>(v5135)
  t532 = extract<55:48>(v5135)
  t533 = extract<47:40>(v5135)
  t534 = extract<39:32>(v5135)
  t535 = extract<31:24>(v5135)
  t536 = extract<23:16>(v5135)
  t537 = extract<15:8>(v5135)
  t538 = extract<63:56>(v5278)
  t539 = extract<55:48>(v5278)
  t540 = extract<47:40>(v5278)
  t541 = extract<39:32>(v5278)
  t542 = extract<31:24>(v5278)
  t543 = extract<23:16>(v5278)
  t544 = extract<15:8>(v5278)
  t545 = extract<63:56>(v5347)
  t546 = extract<55:48>(v5347)
  t547 = extract<47:40>(v5347)
  t548 = extract<39:32>(v5347)
  t549 = extract<31:24>(v5347)
  t550 = extract<23:16>(v5347)
  t551 = extract<15:8>(v5347)
  t552 = extract<63:56>(v5465)
  t553 = extract<55:48>(v5465)
  t554 = extract<47:40>(v5465)
  t555 = extract<39:32>(v5465)
  t556 = extract<31:24>(v5465)
  t557 = extract<23:16>(v5465)
  t558 = extract<15:8>(v5465)
  t559 = extract<63:56>(v5615)
  t560 = extract<55:48>(v5615)
  t561 = extract<47:40>(v5615)
  t562 = extract<39:32>(v5615)
  t563 = extract<31:24>(v5615)
  t564 = extract<23:16>(v5615)
  t565 = extract<15:8>(v5615)
  t566 = extract<63:56>(v5845)
  t567 = extract<55:48>(v5845)
  t568 = extract<47:40>(v5845)
  t569 = extract<39:32>(v5845)
  t570 = extract<31:24>(v5845)
  t571 = extract<23:16>(v5845)
  t572 = extract<15:8>(v5845)
  t573 = extract<63:56>(v6074)
  t574 = extract<55:48>(v6074)
  t575 = extract<47:40>(v6074)
  t576 = extract<39:32>(v6074)
  t577 = extract<31:24>(v6074)
  t578 = extract<23:16>(v6074)
  t579 = extract<15:8>(v6074)
  t580 = extract<63:56>(v6128)
  t581 = extract<55:48>(v6128)
  t582 = extract<47:40>(v6128)
  t583 = extract<39:32>(v6128)
  t584 = extract<31:24>(v6128)
  t585 = extract<23:16>(v6128)
  t586 = extract<15:8>(v6128)
  t587 = extract<63:56>(v6080)
  t588 = extract<55:48>(v6080)
  t589 = extract<47:40>(v6080)
  t590 = extract<39:32>(v6080)
  t591 = extract<31:24>(v6080)
  t592 = extract<23:16>(v6080)
  t593 = extract<15:8>(v6080)
  t594 = extract<63:56>(v6206)
  t595 = extract<55:48>(v6206)
  t596 = extract<47:40>(v6206)
  t597 = extract<39:32>(v6206)
  t598 = extract<31:24>(v6206)
  t599 = extract<23:16>(v6206)
  t600 = extract<15:8>(v6206)
  t601 = extract<63:56>(v6108)
  t602 = extract<55:48>(v6108)
  t603 = extract<47:40>(v6108)
  t604 = extract<39:32>(v6108)
  t605 = extract<31:24>(v6108)
  t606 = extract<23:16>(v6108)
  t607 = extract<15:8>(v6108)
  t608 = extract<63:56>(v6090)
  t609 = extract<55:48>(v6090)
  t610 = extract<47:40>(v6090)
  t611 = extract<39:32>(v6090)
  t612 = extract<31:24>(v6090)
  t613 = extract<23:16>(v6090)
  t614 = extract<15:8>(v6090)
  t615 = extract<63:56>(v6096)
  t616 = extract<55:48>(v6096)
  t617 = extract<47:40>(v6096)
  t618 = extract<39:32>(v6096)
  t619 = extract<31:24>(v6096)
  t620 = extract<23:16>(v6096)
  t621 = extract<15:8>(v6096)
  t622 = extract<63:56>(v6100)
  t623 = extract<55:48>(v6100)
  t624 = extract<47:40>(v6100)
  t625 = extract<39:32>(v6100)
  t626 = extract<31:24>(v6100)
  t627 = extract<23:16>(v6100)
  t628 = extract<15:8>(v6100)
  t629 = extract<63:56>(v6333)
  t630 = extract<55:48>(v6333)
  t631 = extract<47:40>(v6333)
  t632 = extract<39:32>(v6333)
  t633 = extract<31:24>(v6333)
  t634 = extract<23:16>(v6333)
  t635 = extract<15:8>(v6333)
  t636 = extract<63:56>(v6102)
  t637 = extract<55:48>(v6102)
  t638 = extract<47:40>(v6102)
  t639 = extract<39:32>(v6102)
  t640 = extract<31:24>(v6102)
  t641 = extract<23:16>(v6102)
  t642 = extract<15:8>(v6102)
  t643 = extract<63:56>(v6330)
  t644 = extract<55:48>(v6330)
  t645 = extract<47:40>(v6330)
  t646 = extract<39:32>(v6330)
  t647 = extract<31:24>(v6330)
  t648 = extract<23:16>(v6330)
  t649 = extract<15:8>(v6330)
  t650 = extract<63:56>(v6116)
  t651 = extract<55:48>(v6116)
  t652 = extract<47:40>(v6116)
  t653 = extract<39:32>(v6116)
  t654 = extract<31:24>(v6116)
  t655 = extract<23:16>(v6116)
  t656 = extract<15:8>(v6116)
  t657 = extract<63:56>(v6120)
  t658 = extract<55:48>(v6120)
  t659 = extract<47:40>(v6120)
  t660 = extract<39:32>(v6120)
  t661 = extract<31:24>(v6120)
  t662 = extract<23:16>(v6120)
  t663 = extract<15:8>(v6120)
  t664 = extract<63:56>(v6494)
  t665 = extract<55:48>(v6494)
  t666 = extract<47:40>(v6494)
  t667 = extract<39:32>(v6494)
  t668 = extract<31:24>(v6494)
  t669 = extract<23:16>(v6494)
  t670 = extract<15:8>(v6494)
  t671 = extract<63:56>(v6130)
  t672 = extract<55:48>(v6130)
  t673 = extract<47:40>(v6130)
  t674 = extract<39:32>(v6130)
  t675 = extract<31:24>(v6130)
  t676 = extract<23:16>(v6130)
  t677 = extract<15:8>(v6130)
  t678 = extract<63:56>(v6973)
  t679 = extract<55:48>(v6973)
  t680 = extract<47:40>(v6973)
  t681 = extract<39:32>(v6973)
  t682 = extract<31:24>(v6973)
  t683 = extract<23:16>(v6973)
  t684 = extract<15:8>(v6973)
  t685 = (v7537 - v7544)
  t686 = ((v7552 == 1) ? 0x1 : 0x0)
  t687 = extract<63:56>(v7477)
  t688 = extract<55:48>(v7477)
  t689 = extract<47:40>(v7477)
  t690 = extract<39:32>(v7477)
  t691 = extract<31:24>(v7477)
  t692 = extract<23:16>(v7477)
  t693 = extract<15:8>(v7477)
  t694 = (v7611 - v7629)
  t695 = extract<31:0>(v7554)
  t696 = (v7729 - v7736)
  t697 = ((v7744 == 1) ? 0x1 : 0x0)
  t698 = extract<31:0>(v7763)
  t699 = extract<63:56>(v8050)
  t700 = extract<55:48>(v8050)
  t701 = extract<47:40>(v8050)
  t702 = extract<39:32>(v8050)
  t703 = extract<31:24>(v8050)
  t704 = extract<23:16>(v8050)
  t705 = extract<15:8>(v8050)
  t706 = extract<63:56>(v8116)
  t707 = extract<55:48>(v8116)
  t708 = extract<47:40>(v8116)
  t709 = extract<39:32>(v8116)
  t710 = extract<31:24>(v8116)
  t711 = extract<23:16>(v8116)
  t712 = extract<15:8>(v8116)
  t713 = extract<63:56>(v8137)
  t714 = extract<55:48>(v8137)
  t715 = extract<47:40>(v8137)
  t716 = extract<39:32>(v8137)
  t717 = extract<31:24>(v8137)
  t718 = extract<23:16>(v8137)
  t719 = extract<15:8>(v8137)
  t720 = (v8165 - v8172)
  t721 = extract<31:0>(v8189)
  t722 = extract<63:56>(v7899)
  t723 = extract<55:48>(v7899)
  t724 = extract<47:40>(v7899)
  t725 = extract<39:32>(v7899)
  t726 = extract<31:24>(v7899)
  t727 = extract<23:16>(v7899)
  t728 = extract<15:8>(v7899)
  t729 = (v8260 - v8267)
  t730 = ((v8275 == 1) ? 0x1 : 0x0)
  t731 = extract<31:0>(v8277)
  t732 = (v8334 - v8351)
  t733 = extract<31:0>(v8368)
  t734 = ((v8366 == 1) ? 0x1 : 0x0)
  t735 = (((v8275 == 1) ? 0x1 : 0x0) & ((v8187 == 1) ? 0x1 : 0x0))
  t736 = zext<?>(v8482)
  t737 = (v8483 & v8370)
  t738 = extract<63:56>(v8487)
  t739 = extract<55:48>(v8487)
  t740 = extract<47:40>(v8487)
  t741 = extract<39:32>(v8487)
  t742 = extract<31:24>(v8486)
  t743 = extract<23:16>(v8486)
  t744 = extract<15:8>(v8486)
  t745 = (v8509 - v8516)
  t746 = ((v8524 == 0) ? 0x1 : 0x0)
  t747 = (v8583 - v8590)
  t748 = ((v8598 == 0) ? 0x1 : 0x0)
  t749 = extract<31:0>(v8600)
  t750 = (v8657 - v8674)
  t751 = ((v8682 == 0) ? 0x1 : 0x0)
  t752 = extract<7:0>(v7371)
  t753 = zext<?>(v8690)
  t754 = ((((v8598 == 0) ? 0x1 : 0x0) | ((v8524 == 0) ? 0x1 : 0x0)) | ((v8682 == 0) ? 0x1 : 0x0))
  t755 = zext<?>(v8803)
  t756 = (v8804 & 0x1)
  t757 = extract<63:56>(v8810)
  t758 = extract<55:48>(v8810)
  t759 = extract<47:40>(v8810)
  t760 = extract<39:32>(v8810)
  t761 = extract<31:24>(v8809)
  t762 = extract<23:16>(v8809)
  t763 = extract<15:8>(v8809)
  t764 = (v8842 - v8849)
  t765 = ((v8857 == 1) ? 0x1 : 0x0)
  t766 = (v8916 - v8923)
  t767 = extract<31:0>(v8940)
  t768 = extract<31:0>(v8859)
  t769 = (v9019 - v9026)
  t770 = extract<31:0>(v9043)
  t771 = ((v9041 == 1) ? 0x1 : 0x0)
  t772 = extract<63:56>(v9117)
  t773 = extract<55:48>(v9117)
  t774 = extract<47:40>(v9117)
  t775 = extract<39:32>(v9117)
  t776 = extract<31:24>(v9117)
  t777 = extract<23:16>(v9117)
  t778 = extract<15:8>(v9117)
  t779 = extract<63:56>(v9130)
  t780 = extract<55:48>(v9130)
  t781 = extract<47:40>(v9130)
  t782 = extract<39:32>(v9130)
  t783 = extract<31:24>(v9130)
  t784 = extract<23:16>(v9130)
  t785 = extract<15:8>(v9130)
  t786 = extract<63:56>(v9197)
  t787 = extract<55:48>(v9197)
  t788 = extract<47:40>(v9197)
  t789 = extract<39:32>(v9197)
  t790 = extract<31:24>(v9197)
  t791 = extract<23:16>(v9197)
  t792 = extract<15:8>(v9197)
  t793 = ((((v8857 == 1) ? 0x1 : 0x0) & ((v8938 == 1) ? 0x1 : 0x0)) & 0x1)
  t794 = zext<?>(v9243)
  t795 = (v9244 & v9045)
  t796 = extract<63:56>(v9248)
  t797 = extract<55:48>(v9248)
  t798 = extract<47:40>(v9248)
  t799 = extract<39:32>(v9248)
  t800 = extract<31:24>(v9247)
  t801 = extract<23:16>(v9247)
  t802 = extract<15:8>(v9247)
  t803 = extract<63:56>(v9486)
  t804 = extract<55:48>(v9486)
  t805 = extract<47:40>(v9486)
  t806 = extract<39:32>(v9486)
  t807 = extract<31:24>(v9486)
  t808 = extract<23:16>(v9486)
  t809 = extract<15:8>(v9486)
  t810 = extract<63:56>(v9598)
  t811 = extract<55:48>(v9598)
  t812 = extract<47:40>(v9598)
  t813 = extract<39:32>(v9598)
  t814 = extract<31:24>(v9598)
  t815 = extract<23:16>(v9598)
  t816 = extract<15:8>(v9598)
  t817 = extract<63:56>(v9630)
  t818 = extract<55:48>(v9630)
  t819 = extract<47:40>(v9630)
  t820 = extract<39:32>(v9630)
  t821 = extract<31:24>(v9630)
  t822 = extract<23:16>(v9630)
  t823 = extract<15:8>(v9630)
  t824 = extract<63:56>(v9795)
  t825 = extract<55:48>(v9795)
  t826 = extract<47:40>(v9795)
  t827 = extract<39:32>(v9795)
  t828 = extract<31:24>(v9795)
  t829 = extract<23:16>(v9795)
  t830 = extract<15:8>(v9795)
  t831 = extract<63:56>(v9908)
  t832 = extract<55:48>(v9908)
  t833 = extract<47:40>(v9908)
  t834 = extract<39:32>(v9908)
  t835 = extract<31:24>(v9908)
  t836 = extract<23:16>(v9908)
  t837 = extract<15:8>(v9908)
  t838 = extract<63:56>(v9964)
  t839 = extract<55:48>(v9964)
  t840 = extract<47:40>(v9964)
  t841 = extract<39:32>(v9964)
  t842 = extract<31:24>(v9964)
  t843 = extract<23:16>(v9964)
  t844 = extract<15:8>(v9964)
  t845 = (((v8366 == 1) ? 0x1 : 0x0) & ((v8275 == 1) ? 0x1 : 0x0))
  t846 = zext<?>(v10036)
  t847 = (v10040 & v10037)
  t848 = ((((v8524 == 0) ? 0x1 : 0x0) | ((v8682 == 0) ? 0x1 : 0x0)) | ((v8598 == 0) ? 0x1 : 0x0))
  t849 = zext<?>(v10077)
  t850 = (v10078 & 0x1)
  t851 = ((((v9041 == 1) ? 0x1 : 0x0) & ((v8857 == 1) ? 0x1 : 0x0)) & 0x1)
  t852 = zext<?>(v10098)
  t853 = (v10102 & v10099)
  t854 = (0x1 | v10083)
  t855 = (v10147 | v10043)
  t856 = (v10155 | v10105)
  t857 = extract<63:56>(v10615)
  t858 = extract<55:48>(v10615)
  t859 = extract<47:40>(v10615)
  t860 = extract<39:32>(v10615)
  t861 = extract<31:24>(v10615)
  t862 = extract<23:16>(v10615)
  t863 = extract<15:8>(v10615)
  t864 = extract<63:56>(v10644)
  t865 = extract<55:48>(v10644)
  t866 = extract<47:40>(v10644)
  t867 = extract<39:32>(v10644)
  t868 = extract<31:24>(v10644)
  t869 = extract<23:16>(v10644)
  t870 = extract<15:8>(v10644)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180991d5d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b01b86: mov rbp, rsp
    rbp = v2770;

    // 0x180b01b90: mov r15, r12
    r15 = v2673;

    // 0x180b01b93: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b01b9b: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180b01bf3: imul rdi, r12
    rdi = v2860;

    // 0x180b01c1a: mov r8, rax
    r8 = v2794;

    // 0x180b01c1d: xor r8, rdi
    r8 = t1;

    // 0x180b01c20: imul r8, rdi
    r8 = t2;

    // 0x180b01c24: mov rcx, r8
    rcx = v2926;

    // 0x180b01c27: shr rcx, 0x3c
    rcx = t3;

    // 0x180b01c2b: mov rdx, r8
    rdx = v2926;

    // 0x180b01c2e: shr rdx, 0x20
    rdx = t4;

    // 0x180b01c32: shr rdx, cl
    rdx = t5;

    // 0x180b01c35: xor rdx, r8
    rdx = t6;

    // 0x180b01c42: mov r10, rax
    r10 = v2794;

    // 0x180b01c45: xor r10, r9
    r10 = t7;

    // 0x180b01c48: imul r10, r9
    r10 = t8;

    // 0x180b01c4c: mov rcx, r10
    rcx = v2973;

    // 0x180b01c4f: shr rcx, 0x3c
    rcx = t9;

    // 0x180b01c53: mov r8, r10
    r8 = v2973;

    // 0x180b01c56: shr r8, 0x20
    r8 = t10;

    // 0x180b01c5a: shr r8, cl
    r8 = t11;

    // 0x180b01c5d: imul rdx, rdi
    rdx = t12;

    // 0x180b01c61: xor r8, r10
    r8 = t13;

    // 0x180b01c64: imul r8, r9
    r8 = t14;

    // 0x180b01c68: xor r8, rdx
    r8 = t15;

    // 0x180b01c75: mov r10, rax
    r10 = v2794;

    // 0x180b01c78: xor r10, r9
    r10 = t16;

    // 0x180b01c7b: imul r10, r9
    r10 = t17;

    // 0x180b01c7f: mov rcx, r10
    rcx = v3035;

    // 0x180b01c82: shr rcx, 0x3c
    rcx = t18;

    // 0x180b01c86: mov r11, r10
    r11 = v3035;

    // 0x180b01c89: shr r11, 0x20
    r11 = t19;

    // 0x180b01c8d: shr r11, cl
    r11 = t20;

    // 0x180b01c9a: add rdi, r8
    rdi = t21;

    // 0x180b01c9d: xor r11, r10
    r11 = t22;

    // 0x180b01ca0: imul r11, r9
    r11 = t23;

    // 0x180b01ca4: xor r11, rdx
    r11 = t24;

    // 0x180b01cb1: xor r8, r11
    r8 = t25;

    // 0x180b01cbe: mov r10, rax
    r10 = v2794;

    // 0x180b01cc1: xor r10, r9
    r10 = t26;

    // 0x180b01cc4: imul r10, r9
    r10 = t27;

    // 0x180b01cc8: mov rcx, r10
    rcx = v3112;

    // 0x180b01ccb: shr rcx, 0x3c
    rcx = t28;

    // 0x180b01ccf: mov r11, r10
    r11 = v3112;

    // 0x180b01cd2: shr r11, 0x20
    r11 = t29;

    // 0x180b01cd6: shr r11, cl
    r11 = t30;

    // 0x180b01cd9: xor r11, r10
    r11 = t31;

    // 0x180b01cdc: imul r11, r9
    r11 = t32;

    // 0x180b01ce0: xor r11, rdx
    r11 = t33;

    // 0x180b01ced: xor rcx, r11
    rcx = t34;

    // 0x180b01cf2: or rcx, r8
    rcx = t35;

    // 0x180b01cf5: sete bl
    rbx = t36;

    // 0x180b01d02: xor rax, r8
    rax = t37;

    // 0x180b01d05: imul rax, r8
    rax = t38;

    // 0x180b01d09: mov rcx, rax
    rcx = v3193;

    // 0x180b01d0c: shr rcx, 0x3c
    rcx = t39;

    // 0x180b01d10: mov r9, rax
    r9 = v3193;

    // 0x180b01d13: shr r9, 0x20
    r9 = t40;

    // 0x180b01d17: mov r13, qword ptr [r15 + 0x170]
    r13 = v2411;

    // 0x180b01d1e: shr r9, cl
    r9 = t41;

    // 0x180b01d21: xor r9, rax
    r9 = t42;

    // 0x180b01d24: imul r9, r8
    r9 = t43;

    // 0x180b01d28: xor r9, rdx
    r9 = t44;

    // 0x180b01d3d: sete cl
    rcx = t45;

    // 0x180b01d40: and ecx, ebx
    rcx = t46;

    // 0x180b01d42: imul rcx, rdi
    rcx = t47;

    // 0x180b01d4a: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x180b01d4d: add rax, rcx
    rax = t48;

    // 0x180b01d6c: seta r11b
    r11 = t49;

    // 0x180b01d8e: mov rdi, r13
    rdi = v3215;

    // 0x180b01d91: xor rdi, rdx
    rdi = v3341;

    // 0x180b01d98: mov rcx, rdi
    rcx = v3352;

    // 0x180b01d9f: mov r8, rdi
    r8 = v3352;

    // 0x180b01dac: mov r10, r8
    r10 = v3381;

    // 0x180b01db9: mov r8, r13
    r8 = v3215;

    // 0x180b01dbc: xor r8, rdi
    r8 = v3390;

    // 0x180b01dc3: mov rcx, r8
    rcx = v3401;

    // 0x180b01dca: mov r9, r8
    r9 = v3401;

    // 0x180b01e04: mov rdi, r13
    rdi = v3215;

    // 0x180b01e07: xor rdi, rdx
    rdi = v3480;

    // 0x180b01e0e: mov rcx, rdi
    rcx = v3491;

    // 0x180b01e15: mov r8, rdi
    r8 = v3491;

    // 0x180b01e4d: mov rdi, r13
    rdi = v3215;

    // 0x180b01e50: xor rdi, rdx
    rdi = v3565;

    // 0x180b01e57: mov rcx, rdi
    rcx = v3576;

    // 0x180b01e5e: mov r8, rdi
    r8 = v3576;

    // 0x180b01ea5: xor rdi, qword ptr [r15 + 0x178]
    rdi = t50;

    // 0x180b01ec7: or rcx, rax
    rcx = v3699;

    // 0x180b01ed4: imul rax, rcx
    rax = v3736;

    // 0x180b01ee2: imul rdx, rcx
    rdx = v3742;

    // 0x180b01ef5: imul ecx, dword ptr [r15 + 0xf0]
    rcx = t51;

    // 0x180b01f15: mov r10, rcx
    r10 = v3794;

    // 0x180b01f3d: mov rdi, r13
    rdi = v3215;

    // 0x180b01f40: xor rdi, rdx
    rdi = v3836;

    // 0x180b01f47: mov rcx, rdi
    rcx = v3847;

    // 0x180b01f4e: mov rax, rdi
    rax = v3847;

    // 0x180b01f65: mov r9, r13
    r9 = v3215;

    // 0x180b01f68: xor r9, r8
    r9 = v3883;

    // 0x180b01f6f: mov rcx, r9
    rcx = v3894;

    // 0x180b01f76: mov rdi, r9
    rdi = v3894;

    // 0x180b01f98: mov r8, r13
    r8 = v3215;

    // 0x180b01f9b: xor r8, rdx
    r8 = v3945;

    // 0x180b01fa2: mov rcx, r8
    rcx = v3956;

    // 0x180b01fa9: mov r9, r8
    r9 = v3956;

    // 0x180b01ff6: mov r15, qword ptr [rbp - 0x10]
    r15 = v3264;

    // 0x180b01ffa: mov rsi, r15
    rsi = v4058;

    // 0x180b01ffd: neg rsi
    rsi = t52;

    // 0x180b0200e: sub rdi, r15
    rdi = t53;

    // 0x180b02011: add rdi, 0x424a1
    rdi = t54;

    // 0x180b02018: imul rdi, r8
    rdi = v4091;

    // 0x180b0202c: mov r9, r13
    r9 = v3215;

    // 0x180b0202f: xor r9, r8
    r9 = v4112;

    // 0x180b02036: mov rcx, r9
    rcx = v4123;

    // 0x180b0203d: mov r10, r9
    r10 = v4123;

    // 0x180b02044: shr r10, cl
    r10 = v4138;

    // 0x180b0206f: mov r9, rdx
    r9 = v4193;

    // 0x180b02080: mov rsi, r13
    rsi = v3215;

    // 0x180b02083: xor rsi, rdx
    rsi = v4213;

    // 0x180b0208a: mov rcx, rsi
    rcx = v4224;

    // 0x180b02091: mov r8, rsi
    r8 = v4224;

    // 0x180b020a5: sub r8, r15
    r8 = t55;

    // 0x180b020af: mov rax, r8
    rax = v4271;

    // 0x180b020b2: sub rax, rdi
    rax = t56;

    // 0x180b020bf: add r8, rax
    r8 = t57;

    // 0x180b020d0: mov r11, r14
    r11 = v2796;

    // 0x180b020f8: mov r9, r13
    r9 = v3215;

    // 0x180b020fb: xor r9, rsi
    r9 = v4353;

    // 0x180b02102: mov rcx, r9
    rcx = v4364;

    // 0x180b02109: mov rax, r9
    rax = v4364;

    // 0x180b02113: add r8, rdi
    r8 = v4099;

    // 0x180b02127: mov rdi, r13
    rdi = v3215;

    // 0x180b0212a: xor rdi, rsi
    rdi = v4412;

    // 0x180b02131: mov rcx, rdi
    rcx = v4423;

    // 0x180b02138: mov r9, rdi
    r9 = v4423;

    // 0x180b02159: mov rdx, rcx
    rdx = v4472;

    // 0x180b0216d: mov rdi, r13
    rdi = v3215;

    // 0x180b02174: xor rdi, rsi
    rdi = v4492;

    // 0x180b0217b: mov rcx, rdi
    rcx = v4514;

    // 0x180b02182: mov r9, rdi
    r9 = v4514;

    // 0x180b021ac: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4062;

    // 0x180b021b0: sub rsi, r8
    rsi = t58;

    // 0x180b021bd: add rdi, rsi
    rdi = t59;

    // 0x180b021c7: imul rdi, rcx
    rdi = v4602;

    // 0x180b021cb: mov rcx, rdx
    rcx = v4479;

    // 0x180b021df: xor r13, rdx
    r13 = v4638;

    // 0x180b021e6: mov rcx, r13
    rcx = v4647;

    // 0x180b021ed: mov r12, r13
    r12 = v4647;

    // 0x180b021f7: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x180b021fb: mov r10, qword ptr [r9 + 0x38]
    r10 = v2050;

    // 0x180b021ff: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x180b02207: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x180b0220f: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x180b02240: mov r15, qword ptr [rbp - 0x20]
    r15 = v2872;

    // 0x180b02278: mov r14, rdx
    r14 = v4809;

    // 0x180b02285: mov r12, qword ptr [rbp - 0x30]
    r12 = v3215;

    // 0x180b02289: mov r11, r12
    r11 = v4820;

    // 0x180b0228c: xor r11, rdx
    r11 = v4818;

    // 0x180b02293: mov rcx, r11
    rcx = v4831;

    // 0x180b0229a: mov r15, r11
    r15 = v4831;

    // 0x180b022ae: add r15, rsi
    r15 = t60;

    // 0x180b022b1: sub r15, rdi
    r15 = t61;

    // 0x180b022be: add rax, r15
    rax = t62;

    // 0x180b022c5: mov rbx, r14
    rbx = v4816;

    // 0x180b022c8: lea r11, [rdi + rax]
    r11 = v4623;

    // 0x180b022cc: sub rsi, r11
    rsi = t63;

    // 0x180b022d9: add rdx, rsi
    rdx = t64;

    // 0x180b022ec: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3640;

    // 0x180b02300: xor r12, rsi
    r12 = v4959;

    // 0x180b02307: mov rcx, r12
    rcx = v4968;

    // 0x180b0230e: mov r15, r12
    r15 = v4968;

    // 0x180b02326: sub r15, qword ptr [rbp - 0x10]
    r15 = t65;

    // 0x180b0232a: mov rcx, r15
    rcx = v5015;

    // 0x180b0232d: sub rcx, r8
    rcx = t66;

    // 0x180b02330: sub rcx, rdi
    rcx = t67;

    // 0x180b02333: sub rcx, rax
    rcx = v5033;

    // 0x180b02336: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2796;

    // 0x180b02346: mov r9, rax
    r9 = v5060;

    // 0x180b0234d: sub rcx, rdx
    rcx = v5041;

    // 0x180b0235a: add rax, rcx
    rax = t68;

    // 0x180b0235d: add r8, qword ptr [rbp - 0x60]
    r8 = t69;

    // 0x180b02361: add r8, r11
    r8 = t70;

    // 0x180b02364: add r8, rdx
    r8 = v5105;

    // 0x180b02371: add r12, r8
    r12 = t71;

    // 0x180b02378: add r12, rax
    r12 = v5123;

    // 0x180b02388: mov r14, rdi
    r14 = v5049;

    // 0x180b0238b: mov r11, qword ptr [rbp - 0x40]
    r11 = v4680;

    // 0x180b0238f: sub r10, r11
    r10 = t72;

    // 0x180b02392: sub r10, rsi
    r10 = t73;

    // 0x180b0239f: add r8, r10
    r8 = t74;

    // 0x180b023ae: mov rax, rdx
    rax = v5193;

    // 0x180b023b1: or rax, r9
    rax = v5066;

    // 0x180b023b4: mov r9, qword ptr [rbp - 0x38]
    r9 = v4610;

    // 0x180b023b8: or rax, r9
    rax = v5209;

    // 0x180b023bb: or rax, r13
    rax = v5211;

    // 0x180b023be: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4193;

    // 0x180b023c2: mov r10, rcx
    r10 = v5225;

    // 0x180b023c5: mov rdi, rbx
    rdi = v4908;

    // 0x180b023cc: or r10, rbx
    r10 = v4908;

    // 0x180b023cf: or r10, rax
    r10 = v5218;

    // 0x180b023e2: imul r8, r10
    r8 = v5174;

    // 0x180b023e6: add rbx, r8
    rbx = t75;

    // 0x180b023f6: mov rsi, r11
    rsi = v5154;

    // 0x180b023f9: mov rax, qword ptr [rbp - 0x70]
    rax = v4693;

    // 0x180b023fd: sub rax, r11
    rax = t76;

    // 0x180b02400: sub rax, r8
    rax = t77;

    // 0x180b0240d: add r11, rax
    r11 = t78;

    // 0x180b02410: imul r11, r10
    r11 = v5317;

    // 0x180b02424: add rsi, r11
    rsi = t79;

    // 0x180b02427: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3672;

    // 0x180b0242e: mov rax, qword ptr [rbp - 0x78]
    rax = v4706;

    // 0x180b02432: sub rax, r11
    rax = t80;

    // 0x180b02435: or rdx, rcx
    rdx = v5225;

    // 0x180b02449: sub r8, r11
    r8 = t81;

    // 0x180b0244c: sub r8, rdx
    r8 = v5387;

    // 0x180b02459: add r10, r8
    r10 = t82;

    // 0x180b0245c: or rdi, r9
    rdi = v5209;

    // 0x180b0245f: imul r10, rdi
    r10 = v5405;

    // 0x180b02463: lea r8, [rdx + r11]
    r8 = v5355;

    // 0x180b02467: sub rax, rdx
    rax = v5359;

    // 0x180b0246a: add r8, r10
    r8 = t83;

    // 0x180b0246d: sub rax, r10
    rax = t84;

    // 0x180b02470: mov rdx, r13
    rdx = v4952;

    // 0x180b02473: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5060;

    // 0x180b02477: or rdx, rcx
    rdx = v5452;

    // 0x180b0247e: add rax, r8
    rax = v5434;

    // 0x180b0249b: xor r8, qword ptr [rbp - 0xd8]
    r8 = t85;

    // 0x180b024a2: mov r9, qword ptr [rbp - 0x20]
    r9 = v4785;

    // 0x180b024aa: mov r11, qword ptr [rbp - 0x30]
    r11 = v3215;

    // 0x180b024ae: sub r11, r8
    r11 = t86;

    // 0x180b024c3: mov r9, qword ptr [rbp - 0x48]
    r9 = v2792;

    // 0x180b024d9: mov rbx, r9
    rbx = v5536;

    // 0x180b024dc: setne al
    rax = t87;

    // 0x180b024df: or al, dil
    rax = t87;

    // 0x180b024e2: and al, r10b
    rax = t88;

    // 0x180b024e8: or rsi, rdx
    rsi = v5454;

    // 0x180b024eb: mov rax, r11
    rax = v5510;

    // 0x180b024f2: add rax, r8
    rax = v5492;

    // 0x180b024fc: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3817;

    // 0x180b02503: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4719;

    // 0x180b0250e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3794;

    // 0x180b02518: add rdx, r8
    rdx = v5638;

    // 0x180b0251b: add rdx, qword ptr [rbp - 0xc0]
    rdx = v4023;

    // 0x180b0253d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4732;

    // 0x180b02565: add rsi, rdx
    rsi = v5722;

    // 0x180b02579: add rax, qword ptr [rbp - 0xa8]
    rax = t89;

    // 0x180b02580: mov r8, qword ptr [rbp - 0x50]
    r8 = v4193;

    // 0x180b02588: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4062;

    // 0x180b0258c: sub rsi, rax
    rsi = v5765;

    // 0x180b02599: add rdx, rsi
    rdx = t90;

    // 0x180b025a0: sub r15, rax
    r15 = v5015;

    // 0x180b025a3: sub r15, rdx
    r15 = v5789;

    // 0x180b025b0: add rsi, r15
    rsi = t91;

    // 0x180b025b3: add rax, qword ptr [rbp - 0x60]
    rax = v3281;

    // 0x180b025b7: add rax, rdx
    rax = v5815;

    // 0x180b025c4: add rdx, rax
    rdx = t92;

    // 0x180b025cb: add rdx, rsi
    rdx = v5833;

    // 0x180b025df: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4040;

    // 0x180b025e6: imul rax, r10
    rax = v5864;

    // 0x180b025f4: imul r10, rdx
    r10 = v5872;

    // 0x180b02609: sub r10, rdx
    r10 = v5874;

    // 0x180b02619: imul rsi, qword ptr [rbp - 0x38]
    rsi = v5902;

    // 0x180b02633: sub r10, r8
    r10 = v5914;

    // 0x180b02647: sub r10, r9
    r10 = v5936;

    // 0x180b0265f: add rax, rdx
    rax = v5980;

    // 0x180b02665: add rax, r8
    rax = v5996;

    // 0x180b02668: add rax, r9
    rax = v6004;

    // 0x180b0266b: add rax, rdi
    rax = v6012;

    // 0x180b0267b: add rdx, r12
    rdx = t93;

    // 0x180b0267e: mov r12, rbx
    r12 = v5582;

    // 0x180b02688: pop rbp
    rbp = v2057;

    // 0x1803f178a: mov rsp, r12
    rsp = v6046;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5278;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5347;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5465;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v5615;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5730;

    // 0x180390143: pop rax
    rax = v6128;

    // 0x18039025e: pop rbx
    rbx = v6108;

    // 0x18039025f: pop rax
    rax = v6206;

    // 0x1803901b4: pop rax
    rax = v6333;

    // 0x180f13d7d: mov rax, qword ptr [r12]
    rax = v6760;

    // 0x18058744e: mov rbp, rsp
    rbp = v6853;

    // 0x180587458: mov r9, qword ptr [r12 + 0x50]
    r9 = v6317;

    // 0x18058745d: mov r15, qword ptr [r12 + 0x198]
    r15 = v6814;

    // 0x180587484: mov rsi, rcx
    rsi = v6905;

    // 0x18058748b: mov rax, qword ptr [r12 + 0xc0]
    rax = v6481;

    // 0x1805874ad: imul rdx, rsi
    rdx = v6942;

    // 0x1805874c5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6330;

    // 0x1805874d4: add rcx, rsi
    rcx = t94;

    // 0x1805874d7: sub rcx, r10
    rcx = t95;

    // 0x1805874da: sub rcx, rdx
    rcx = t96;

    // 0x1805874e1: mov r14, r8
    r14 = v6971;

    // 0x1805874ea: add r10, rcx
    r10 = v7024;

    // 0x180587521: mov rdi, r9
    rdi = v6875;

    // 0x18058752b: mov rcx, rdi
    rcx = v7102;

    // 0x180587532: mov rdx, rdi
    rdx = v7102;

    // 0x180587546: mov r10, r9
    r10 = v6875;

    // 0x180587549: mov r11, r9
    r11 = v6875;

    // 0x180587553: mov rcx, r10
    rcx = v7144;

    // 0x18058755a: mov r13, r10
    r13 = v7144;

    // 0x180587598: mov rsi, r9
    rsi = v6875;

    // 0x1805875a2: mov rcx, rsi
    rcx = v7240;

    // 0x1805875a9: mov rdi, rsi
    rdi = v7240;

    // 0x1805875dc: mov rsi, r11
    rsi = v7135;

    // 0x1805875e6: mov rcx, rsi
    rcx = v7314;

    // 0x1805875ed: mov rdi, rsi
    rdi = v7314;

    // 0x18058760e: mov rbx, qword ptr [r12 + 0x170]
    rbx = v6494;

    // 0x180587628: mov rdi, rbx
    rdi = v7371;

    // 0x18058762b: xor rdi, rdx
    rdi = t97;

    // 0x18058762e: imul rdi, rdx
    rdi = t98;

    // 0x180587632: mov rcx, rdi
    rcx = v7390;

    // 0x180587635: shr rcx, 0x3c
    rcx = t99;

    // 0x180587639: mov rsi, rdi
    rsi = v7390;

    // 0x18058763c: shr rsi, 0x20
    rsi = t100;

    // 0x180587640: shr rsi, cl
    rsi = t101;

    // 0x180587643: xor rsi, rdi
    rsi = t102;

    // 0x180587646: imul rsi, rdx
    rsi = t103;

    // 0x180587654: mov rdi, rbx
    rdi = v7371;

    // 0x180587657: xor rdi, rdx
    rdi = t104;

    // 0x18058765a: imul rdi, rdx
    rdi = t105;

    // 0x18058765e: mov rcx, rdi
    rcx = v7441;

    // 0x180587661: shr rcx, 0x3c
    rcx = t106;

    // 0x180587665: mov r11, rdi
    r11 = v7441;

    // 0x180587668: shr r11, 0x20
    r11 = t107;

    // 0x18058766c: shr r11, cl
    r11 = t108;

    // 0x18058766f: xor r11, rdi
    r11 = t109;

    // 0x180587672: imul r11, rdx
    r11 = t110;

    // 0x180587697: xor rsi, r11
    rsi = t111;

    // 0x1805876a7: sete al
    rax = t112;

    // 0x1805876b7: mov rdi, rbx
    rdi = v7371;

    // 0x1805876ba: xor rdi, rsi
    rdi = t113;

    // 0x1805876bd: imul rdi, rsi
    rdi = t114;

    // 0x1805876c1: mov rcx, rdi
    rcx = v7571;

    // 0x1805876c4: shr rcx, 0x3c
    rcx = t115;

    // 0x1805876c8: mov r8, rdi
    r8 = v7571;

    // 0x1805876cb: shr r8, 0x20
    r8 = t116;

    // 0x1805876cf: shr r8, cl
    r8 = t117;

    // 0x1805876d2: xor r8, rdi
    r8 = t118;

    // 0x1805876d5: imul r8, rsi
    r8 = t119;

    // 0x1805876d9: xor r8, r11
    r8 = t120;

    // 0x1805876ef: sete sil
    rsi = t121;

    // 0x1805876f3: mov r9, rsi
    r9 = v7646;

    // 0x180587707: mov rdi, rbx
    rdi = v7371;

    // 0x18058770a: xor rdi, rsi
    rdi = t122;

    // 0x18058770d: imul rdi, rsi
    rdi = t123;

    // 0x180587711: mov rcx, rdi
    rcx = v7672;

    // 0x180587714: shr rcx, 0x3c
    rcx = t124;

    // 0x180587718: mov r8, rdi
    r8 = v7672;

    // 0x18058771b: shr r8, 0x20
    r8 = t125;

    // 0x18058771f: shr r8, cl
    r8 = t126;

    // 0x180587722: xor r8, rdi
    r8 = t127;

    // 0x180587725: imul r8, rsi
    r8 = t128;

    // 0x180587729: mov ecx, eax
    rcx = t129;

    // 0x18058772b: and cl, r9b
    rcx = t130;

    // 0x18058772e: and cl, r14b
    rcx = t131;

    // 0x180587731: xor r8, r11
    r8 = t132;

    // 0x180587750: sete dil
    rdi = t133;

    // 0x180587772: or rax, rcx
    rax = v7808;

    // 0x18058777c: or rsi, r10
    rsi = v7499;

    // 0x180587786: or rax, rsi
    rax = v7839;

    // 0x1805877a1: add rax, rcx
    rax = v7870;

    // 0x1805877a4: mov r11, rax
    r11 = v7872;

    // 0x1805877b4: imul rax, rbx
    rax = t134;

    // 0x1805877c2: mov rsi, rax
    rsi = v7891;

    // 0x1805877c5: mov r10, rax
    r10 = v7891;

    // 0x1805877c8: xor rsi, rdx
    rsi = t135;

    // 0x1805877cb: imul rsi, rdx
    rsi = t136;

    // 0x1805877cf: mov rcx, rsi
    rcx = v7908;

    // 0x1805877d2: shr rcx, 0x3c
    rcx = t137;

    // 0x1805877d6: mov rax, rsi
    rax = v7908;

    // 0x1805877d9: shr rax, 0x20
    rax = t138;

    // 0x1805877dd: shr rax, cl
    rax = t139;

    // 0x1805877ea: mov r8, r10
    r8 = v7899;

    // 0x1805877ed: xor r8, rdi
    r8 = t140;

    // 0x1805877f0: imul r8, rdi
    r8 = t141;

    // 0x1805877f4: mov rcx, r8
    rcx = v7948;

    // 0x1805877f7: shr rcx, 0x3c
    rcx = t142;

    // 0x1805877fb: mov r9, r8
    r9 = v7948;

    // 0x1805877fe: shr r9, 0x20
    r9 = t143;

    // 0x180587802: shr r9, cl
    r9 = t144;

    // 0x180587805: xor rax, rsi
    rax = t145;

    // 0x180587808: imul rax, rdx
    rax = t146;

    // 0x18058780c: xor r9, r8
    r9 = t147;

    // 0x18058780f: imul r9, rdi
    r9 = t148;

    // 0x18058781d: mov rsi, r10
    rsi = v7899;

    // 0x180587820: xor rsi, rdx
    rsi = t149;

    // 0x180587823: imul rsi, rdx
    rsi = t150;

    // 0x180587827: mov rcx, rsi
    rcx = v8010;

    // 0x18058782a: shr rcx, 0x3c
    rcx = t151;

    // 0x18058782e: mov rdi, rsi
    rdi = v8010;

    // 0x180587831: shr rdi, 0x20
    rdi = t152;

    // 0x180587835: shr rdi, cl
    rdi = t153;

    // 0x180587838: xor rdi, rsi
    rdi = t154;

    // 0x18058783b: imul rdi, rdx
    rdi = t155;

    // 0x18058783f: imul r11, qword ptr [r12 + 0x38]
    r11 = t156;

    // 0x18058786d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v6140;

    // 0x18058787c: add rcx, qword ptr [r12 + 0x138]
    rcx = t157;

    // 0x18058788b: mov rcx, r9
    rcx = v7995;

    // 0x18058788e: xor rcx, rax
    rcx = t158;

    // 0x1805878a2: add r9, rcx
    r9 = t159;

    // 0x1805878a5: xor rdi, rax
    rdi = t160;

    // 0x1805878b7: sete dl
    rdx = t161;

    // 0x1805878ce: mov rdi, r10
    rdi = v7899;

    // 0x1805878d1: xor rdi, rsi
    rdi = t162;

    // 0x1805878d4: imul rdi, rsi
    rdi = t163;

    // 0x1805878d8: mov rcx, rdi
    rcx = v8220;

    // 0x1805878db: shr rcx, 0x3c
    rcx = t164;

    // 0x1805878df: mov r8, rdi
    r8 = v8220;

    // 0x1805878e2: shr r8, 0x20
    r8 = t165;

    // 0x1805878e6: shr r8, cl
    r8 = t166;

    // 0x1805878e9: xor r8, rdi
    r8 = t167;

    // 0x1805878ec: imul r8, rsi
    r8 = t168;

    // 0x1805878f0: xor r8, rax
    r8 = t169;

    // 0x180587900: sete r11b
    r11 = t170;

    // 0x180587912: mov rdi, r10
    rdi = v7899;

    // 0x180587915: xor rdi, rsi
    rdi = t171;

    // 0x180587918: imul rdi, rsi
    rdi = t172;

    // 0x18058791c: mov rcx, rdi
    rcx = v8294;

    // 0x18058791f: shr rcx, 0x3c
    rcx = t173;

    // 0x180587923: mov r8, rdi
    r8 = v8294;

    // 0x180587926: shr r8, 0x20
    r8 = t174;

    // 0x18058792a: shr r8, cl
    r8 = t175;

    // 0x18058792d: xor r8, rdi
    r8 = t176;

    // 0x180587930: imul r8, rsi
    r8 = t177;

    // 0x180587934: xor r8, rax
    r8 = t178;

    // 0x180587937: mov esi, r11d
    rsi = t179;

    // 0x18058793a: and sil, dl
    rsi = t180;

    // 0x18058794c: sete cl
    rcx = t181;

    // 0x18058794f: mov edx, ecx
    rdx = t182;

    // 0x18058795e: mov r8, rbx
    r8 = v7371;

    // 0x180587961: xor r8, rdi
    r8 = t183;

    // 0x180587964: imul r8, rdi
    r8 = t184;

    // 0x180587968: mov rcx, r8
    rcx = v8391;

    // 0x18058796b: shr rcx, 0x3c
    rcx = t185;

    // 0x18058796f: mov rax, r8
    rax = v8391;

    // 0x180587972: shr rax, 0x20
    rax = t186;

    // 0x180587976: shr rax, cl
    rax = t187;

    // 0x180587979: xor rax, r8
    rax = t188;

    // 0x18058797c: imul rax, rdi
    rax = t189;

    // 0x18058798a: mov r8, rbx
    r8 = v7371;

    // 0x18058798d: xor r8, rdi
    r8 = t190;

    // 0x180587990: imul r8, rdi
    r8 = t191;

    // 0x180587994: mov rcx, r8
    rcx = v8442;

    // 0x180587997: shr rcx, 0x3c
    rcx = t192;

    // 0x18058799b: mov r11, r8
    r11 = v8442;

    // 0x18058799e: shr r11, 0x20
    r11 = t193;

    // 0x1805879a2: shr r11, cl
    r11 = t194;

    // 0x1805879a5: xor r11, r8
    r11 = t195;

    // 0x1805879a8: imul r11, rdi
    r11 = t196;

    // 0x1805879ac: movzx ecx, sil
    rcx = t197;

    // 0x1805879b0: and ecx, edx
    rcx = t198;

    // 0x1805879b9: imul r9, rcx
    r9 = t199;

    // 0x1805879bd: xor r11, rax
    r11 = t200;

    // 0x1805879cd: setne dl
    rdx = t201;

    // 0x1805879dd: mov rdi, rbx
    rdi = v7371;

    // 0x1805879e0: xor rdi, rsi
    rdi = t202;

    // 0x1805879e3: imul rdi, rsi
    rdi = t203;

    // 0x1805879e7: mov rcx, rdi
    rcx = v8543;

    // 0x1805879ea: shr rcx, 0x3c
    rcx = t204;

    // 0x1805879ee: mov r8, rdi
    r8 = v8543;

    // 0x1805879f1: shr r8, 0x20
    r8 = t205;

    // 0x1805879f5: shr r8, cl
    r8 = t206;

    // 0x1805879f8: xor r8, rdi
    r8 = t207;

    // 0x1805879fb: imul r8, rsi
    r8 = t208;

    // 0x1805879ff: xor r8, rax
    r8 = t209;

    // 0x180587a0f: setne r10b
    r10 = t210;

    // 0x180587a21: mov rdi, rbx
    rdi = v7371;

    // 0x180587a24: xor rdi, rsi
    rdi = t211;

    // 0x180587a27: imul rdi, rsi
    rdi = t212;

    // 0x180587a2b: mov rcx, rdi
    rcx = v8617;

    // 0x180587a2e: shr rcx, 0x3c
    rcx = t213;

    // 0x180587a32: mov r8, rdi
    r8 = v8617;

    // 0x180587a35: shr r8, 0x20
    r8 = t214;

    // 0x180587a39: shr r8, cl
    r8 = t215;

    // 0x180587a3c: xor r8, rdi
    r8 = t216;

    // 0x180587a3f: imul r8, rsi
    r8 = t217;

    // 0x180587a43: xor r8, rax
    r8 = t218;

    // 0x180587a46: mov esi, r10d
    rsi = t219;

    // 0x180587a49: or sil, dl
    rsi = t220;

    // 0x180587a59: setne dl
    rdx = t221;

    // 0x180587a5f: movzx r11d, bl
    r11 = t222;

    // 0x180587a6d: mov r8, r11
    r8 = v8692;

    // 0x180587a70: xor r8, rdi
    r8 = t223;

    // 0x180587a73: imul r8, rdi
    r8 = t224;

    // 0x180587a77: mov rcx, r8
    rcx = v8705;

    // 0x180587a7a: shr rcx, 0x3c
    rcx = t225;

    // 0x180587a7e: mov rax, r8
    rax = v8705;

    // 0x180587a81: shr rax, 0x20
    rax = t226;

    // 0x180587a85: shr rax, cl
    rax = t227;

    // 0x180587a88: xor rax, r8
    rax = t228;

    // 0x180587a8b: imul rax, rdi
    rax = t229;

    // 0x180587a99: mov r8, r11
    r8 = v8692;

    // 0x180587a9c: xor r8, rdi
    r8 = t230;

    // 0x180587a9f: imul r8, rdi
    r8 = t231;

    // 0x180587aa3: mov rcx, r8
    rcx = v8756;

    // 0x180587aa6: shr rcx, 0x3c
    rcx = t232;

    // 0x180587aaa: mov r15, r8
    r15 = v8756;

    // 0x180587aad: shr r15, 0x20
    r15 = t233;

    // 0x180587ab1: shr r15, cl
    r15 = t234;

    // 0x180587ab4: xor r15, r8
    r15 = t235;

    // 0x180587ab7: imul r15, rdi
    r15 = t236;

    // 0x180587abb: or sil, dl
    rsi = t237;

    // 0x180587abe: movzx ecx, sil
    rcx = t238;

    // 0x180587ac2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6905;

    // 0x180587ac6: and ecx, edx
    rcx = t239;

    // 0x180587ad6: sub r14, r9
    r14 = t240;

    // 0x180587ad9: imul r14, rcx
    r14 = t241;

    // 0x180587add: xor r15, rax
    r15 = t242;

    // 0x180587aed: sete r15b
    r15 = t243;

    // 0x180587aff: mov rdi, r11
    rdi = v8692;

    // 0x180587b02: xor rdi, rsi
    rdi = t244;

    // 0x180587b05: imul rdi, rsi
    rdi = t245;

    // 0x180587b09: mov rcx, rdi
    rcx = v8876;

    // 0x180587b0c: shr rcx, 0x3c
    rcx = t246;

    // 0x180587b10: mov r8, rdi
    r8 = v8876;

    // 0x180587b13: shr r8, 0x20
    r8 = t247;

    // 0x180587b17: shr r8, cl
    r8 = t248;

    // 0x180587b1a: xor r8, rdi
    r8 = t249;

    // 0x180587b1d: imul r8, rsi
    r8 = t250;

    // 0x180587b21: xor r8, rax
    r8 = t251;

    // 0x180587b33: sete sil
    rsi = t252;

    // 0x180587b44: mov rdi, r11
    rdi = v8692;

    // 0x180587b47: xor rdi, r8
    rdi = t253;

    // 0x180587b4a: imul rdi, r8
    rdi = t254;

    // 0x180587b4e: mov rcx, rdi
    rcx = v8960;

    // 0x180587b51: shr rcx, 0x3c
    rcx = t255;

    // 0x180587b55: mov r10, r12
    r10 = v6756;

    // 0x180587b58: mov r12, rdi
    r12 = v8960;

    // 0x180587b5b: shr r12, 0x20
    r12 = t256;

    // 0x180587b5f: shr r12, cl
    r12 = t257;

    // 0x180587b62: xor r12, rdi
    r12 = t258;

    // 0x180587b65: imul r12, r8
    r12 = t259;

    // 0x180587b69: mov r8d, r15d
    r8 = t260;

    // 0x180587b6c: and r8b, sil
    r8 = t261;

    // 0x180587b6f: and r8b, dl
    r8 = t262;

    // 0x180587b72: xor r12, rax
    r12 = t263;

    // 0x180587b84: sete dl
    rdx = t264;

    // 0x180587b87: mov r15d, edx
    r15 = t265;

    // 0x180587b97: xor r11, rsi
    r11 = t266;

    // 0x180587b9a: imul r11, rsi
    r11 = t267;

    // 0x180587b9e: mov rcx, r11
    rcx = v9064;

    // 0x180587ba1: shr rcx, 0x3c
    rcx = t268;

    // 0x180587ba5: mov rdi, r11
    rdi = v9064;

    // 0x180587ba8: shr rdi, 0x20
    rdi = t269;

    // 0x180587bac: shr rdi, cl
    rdi = t270;

    // 0x180587bb3: mov r12, qword ptr [r10]
    r12 = v6793;

    // 0x180587bbd: mov rcx, qword ptr [r10 + 0x80]
    rcx = v6090;

    // 0x180587bcb: mov rcx, qword ptr [r10 + 0x178]
    rcx = v6130;

    // 0x180587bff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7032;

    // 0x180587c0e: xor rdi, r11
    rdi = t271;

    // 0x180587c11: imul rdi, rsi
    rdi = t272;

    // 0x180587c15: xor rdi, rax
    rdi = t273;

    // 0x180587c1f: add r14, r9
    r14 = t274;

    // 0x180587c22: mov rax, rdi
    rax = v9197;

    // 0x180587c25: sub rax, r14
    rax = t275;

    // 0x180587c32: add rdi, rax
    rdi = t276;

    // 0x180587c35: movzx eax, r8b
    rax = t277;

    // 0x180587c39: and eax, r15d
    rax = t278;

    // 0x180587c40: imul rdi, rax
    rdi = t279;

    // 0x180587c4e: mov r8, qword ptr [rbp - 0x78]
    r8 = v6875;

    // 0x180587c59: mov rcx, r8
    rcx = v9281;

    // 0x180587c60: mov rax, r8
    rax = v9281;

    // 0x180587c6a: add rdi, r14
    rdi = t280;

    // 0x180587c77: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6877;

    // 0x180587c8f: sub r10, rdi
    r10 = t281;

    // 0x180587c92: imul r10, rcx
    r10 = v9360;

    // 0x180587c96: sub rax, rdi
    rax = t282;

    // 0x180587c99: sub rax, r10
    rax = t283;

    // 0x180587c9c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8810;

    // 0x180587ca0: mov r13, rdx
    r13 = v9388;

    // 0x180587ca3: imul r13, rbx
    r13 = t284;

    // 0x180587cb1: mov r15, r13
    r15 = v9392;

    // 0x180587cb4: imul r15, r11
    r15 = t285;

    // 0x180587cc2: imul r9, rbx
    r9 = t286;

    // 0x180587cc6: mov r8, rbx
    r8 = v7371;

    // 0x180587cc9: imul r8, r11
    r8 = t287;

    // 0x180587cd0: imul r11, rbx
    r11 = t288;

    // 0x180587cde: xor rbx, rsi
    rbx = t289;

    // 0x180587ce1: imul rbx, rsi
    rbx = t290;

    // 0x180587ce5: mov rcx, rbx
    rcx = v9436;

    // 0x180587ce8: shr rcx, 0x3c
    rcx = t291;

    // 0x180587cec: mov r14, rbx
    r14 = v9436;

    // 0x180587cef: shr r14, 0x20
    r14 = t292;

    // 0x180587cf3: shr r14, cl
    r14 = t293;

    // 0x180587d00: add rcx, rax
    rcx = t294;

    // 0x180587d03: xor r14, rbx
    r14 = t295;

    // 0x180587d06: imul r14, rsi
    r14 = t296;

    // 0x180587d0a: xor r14, qword ptr [rbp - 0x28]
    r14 = t297;

    // 0x180587d15: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7499;

    // 0x180587d1d: lea rax, [r10 + rcx]
    rax = v9368;

    // 0x180587d21: add rax, rdi
    rax = t298;

    // 0x180587d24: mov rsi, r14
    rsi = v9486;

    // 0x180587d27: sub rsi, rdi
    rsi = t299;

    // 0x180587d2a: sub rsi, r10
    rsi = t300;

    // 0x180587d2d: sub rsi, rcx
    rsi = v9530;

    // 0x180587d3a: sub rcx, rax
    rcx = t301;

    // 0x180587d3d: add rax, r12
    rax = t302;

    // 0x180587d45: add rax, rcx
    rax = v9556;

    // 0x180587d48: sub rsi, rcx
    rsi = v9538;

    // 0x180587d55: add rdi, rsi
    rdi = t303;

    // 0x180587d5d: add rdi, rax
    rdi = v9568;

    // 0x180587d64: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8973;

    // 0x180587d6b: mov rax, qword ptr [rbp - 0xe8]
    rax = v8050;

    // 0x180587d76: mov rdi, rcx
    rdi = v9617;

    // 0x180587d79: mov rax, qword ptr [rbp - 0xd0]
    rax = v8097;

    // 0x180587d88: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8116;

    // 0x180587d8f: sub rsi, rax
    rsi = v9651;

    // 0x180587d92: add rax, qword ptr [rbp - 0xe0]
    rax = v8067;

    // 0x180587d99: mov rcx, rax
    rcx = v9661;

    // 0x180587da9: mov r14, qword ptr [rbp - 0x100]
    r14 = v7821;

    // 0x180587db4: add rax, rsi
    rax = v9673;

    // 0x180587dc9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9117;

    // 0x180587dd0: imul rdi, rcx
    rdi = t304;

    // 0x180587dd4: mov rax, rbx
    rax = v9504;

    // 0x180587dd7: or rax, qword ptr [rbp - 0x18]
    rax = v9345;

    // 0x180587ddb: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9248;

    // 0x180587ddf: mov rbx, rsi
    rbx = v9725;

    // 0x180587de2: or rbx, rdx
    rbx = t305;

    // 0x180587de5: mov r10, rbx
    r10 = v9729;

    // 0x180587de8: or r10, rax
    r10 = t306;

    // 0x180587deb: imul r10, rcx
    r10 = t307;

    // 0x180587dfe: imul rdx, r10
    rdx = t308;

    // 0x180587e02: add rdx, rdi
    rdx = t309;

    // 0x180587e05: imul rcx, r12
    rcx = t310;

    // 0x180587e09: add rcx, qword ptr [rbp - 0x120]
    rcx = t311;

    // 0x180587e1a: imul r10, rdi
    r10 = t312;

    // 0x180587e1e: add r10, rcx
    r10 = t313;

    // 0x180587e25: add r10, rdx
    r10 = v9757;

    // 0x180587e28: mov r12, qword ptr [rbp - 0x30]
    r12 = v8973;

    // 0x180587e34: add r15, qword ptr [rbp - 0xc8]
    r15 = t314;

    // 0x180587e45: imul r13, rcx
    r13 = t315;

    // 0x180587e49: add r9, r13
    r9 = t316;

    // 0x180587e4c: imul r9, rsi
    r9 = t317;

    // 0x180587e50: add r15, r9
    r15 = t318;

    // 0x180587e53: sub r13, r9
    r13 = t319;

    // 0x180587e56: add r8, r13
    r8 = t320;

    // 0x180587e59: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9173;

    // 0x180587e60: add r11, rdx
    r11 = v9423;

    // 0x180587e63: add r11, r13
    r11 = t321;

    // 0x180587e66: imul r8, rax
    r8 = v9858;

    // 0x180587e6a: add r15, r8
    r15 = t322;

    // 0x180587e6d: sub r11, r8
    r11 = t323;

    // 0x180587e74: add r11, r15
    r11 = v9888;

    // 0x180587e7f: or rax, r14
    rax = v9718;

    // 0x180587e82: mov r14, qword ptr [rbp - 0xc0]
    r14 = v8487;

    // 0x180587e89: or rax, r14
    rax = t324;

    // 0x180587e8c: or rax, rbx
    rax = t325;

    // 0x180587e8f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9130;

    // 0x180587e96: sub rcx, rdx
    rcx = v9950;

    // 0x180587e99: imul rax, rcx
    rax = t326;

    // 0x180587e9d: add rax, rdx
    rax = v9960;

    // 0x180587eb2: mov r12, qword ptr [rbp - 0xa8]
    r12 = v9156;

    // 0x180587eb9: mov rax, r12
    rax = v9985;

    // 0x180587ebf: mov rcx, rax
    rcx = v9989;

    // 0x180587ecc: mov rax, r12
    rax = v9985;

    // 0x180587ed3: add rdx, rax
    rdx = v10000;

    // 0x180587ed6: mov r15, qword ptr [rbp - 0xb0]
    r15 = v9143;

    // 0x180587ee1: add r11, rdx
    r11 = v10004;

    // 0x180587ee4: mov eax, dword ptr [rbp - 0x3c]
    rax = t327;

    // 0x180587ee7: and al, byte ptr [rbp - 5]
    rax = t328;

    // 0x180587eea: movzx eax, al
    rax = t329;

    // 0x180587eed: mov esi, dword ptr [rbp - 0x40]
    rsi = t330;

    // 0x180587ef0: and esi, eax
    rsi = t331;

    // 0x180587ef2: mov al, byte ptr [rbp - 3]
    rax = t332;

    // 0x180587ef5: or al, byte ptr [rbp - 2]
    rax = t333;

    // 0x180587ef8: or al, byte ptr [rbp - 4]
    rax = t334;

    // 0x180587efb: mov edi, dword ptr [rbp - 0x34]
    rdi = t335;

    // 0x180587efe: and dil, byte ptr [rbp - 1]
    rdi = t336;

    // 0x180587f02: movzx edx, al
    rdx = t337;

    // 0x180587f05: mov rax, qword ptr [rbp - 0x60]
    rax = v6905;

    // 0x180587f09: and edx, eax
    rdx = t338;

    // 0x180587f0b: and dil, al
    rdi = t339;

    // 0x180587f0e: movzx eax, dil
    rax = t340;

    // 0x180587f12: mov edi, dword ptr [rbp - 0x38]
    rdi = t341;

    // 0x180587f15: and edi, eax
    rdi = t342;

    // 0x180587f17: mov al, byte ptr [rbp - 7]
    rax = t343;

    // 0x180587f1a: and al, byte ptr [rbp - 8]
    rax = t343;

    // 0x180587f1d: and al, byte ptr [rbp - 9]
    rax = t343;

    // 0x180587f23: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6877;

    // 0x180587f2c: or eax, edx
    rax = t344;

    // 0x180587f2e: or eax, esi
    rax = t345;

    // 0x180587f30: or eax, edi
    rax = t346;

    // 0x180587f32: mov rsi, rax
    rsi = v10164;

    // 0x180587f3c: mov r10, rax
    r10 = v10177;

    // 0x180587f3f: mov rdi, rdx
    rdi = v10178;

    // 0x180587f42: add rdi, rsi
    rdi = v10173;

    // 0x180587f4f: mov rsi, rdi
    rsi = v10186;

    // 0x180587f59: mov r9, rax
    r9 = v10202;

    // 0x180587f5c: mov r8, rdx
    r8 = v10203;

    // 0x180587f6d: add r8, rax
    r8 = v10213;

    // 0x180587f70: add r8, rsi
    r8 = v10198;

    // 0x180587f73: add r9, rcx
    r9 = v9994;

    // 0x180587f79: mov edx, dword ptr [rbp - 0x44]
    rdx = t347;

    // 0x180587f7c: and dl, byte ptr [rbp - 6]
    rdx = t348;

    // 0x180587f7f: mov rax, qword ptr [rbp - 0x110]
    rax = v7014;

    // 0x180587f86: mov rcx, rbx
    rcx = v10131;

    // 0x180587f8b: and dl, al
    rdx = t349;

    // 0x180587f90: mov rbx, qword ptr [rbp - 0x118]
    rbx = v7646;

    // 0x180587fb3: mov rax, r12
    rax = v9985;

    // 0x180587fb9: mov rcx, rax
    rcx = v10305;

    // 0x180587fbc: add rdx, rsi
    rdx = v10297;

    // 0x180587fbf: mov rax, r15
    rax = v10012;

    // 0x180587fc6: add rax, rdx
    rax = v10312;

    // 0x180587fc9: mov rsi, rax
    rsi = v10326;

    // 0x180587fda: imul r13, r10
    r13 = 0x0;

    // 0x180587fde: mov rax, r10
    rax = v10182;

    // 0x180587fe4: add rdx, r13
    rdx = v10342;

    // 0x180587fe7: add rdx, rdi
    rdx = v10338;

    // 0x180587fea: add rax, rcx
    rax = v10310;

    // 0x180587ff8: add rax, r9
    rax = v10233;

    // 0x180587ffe: mov r12, qword ptr [rbp - 0x30]
    r12 = v8973;

    // 0x18058801c: add rax, qword ptr [rbp - 0x108]
    rax = t350;

    // 0x180588023: mov r8, r14
    r8 = v9934;

    // 0x180588026: imul rax, r14
    rax = t351;

    // 0x180588034: sub rcx, rax
    rcx = t352;

    // 0x180588037: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8810;

    // 0x18058803b: imul rcx, rbx
    rcx = t353;

    // 0x18058803f: add rcx, rax
    rcx = t354;

    // 0x180588042: mov r14, qword ptr [rbp - 0x90]
    r14 = v9104;

    // 0x180588049: lea rdx, [rcx + r14]
    rdx = t355;

    // 0x180588057: sub rax, rdx
    rax = t356;

    // 0x18058805a: mov r15, qword ptr [rbp - 0x50]
    r15 = v9248;

    // 0x18058805e: imul rax, r15
    rax = t357;

    // 0x18058806c: imul rdi, r8
    rdi = t358;

    // 0x180588070: movabs rsi, 0x1f14580a869dff3b
    rsi = 0x1f14580a869dff3b;

    // 0x18058807a: imul r8, rsi
    r8 = t359;

    // 0x18058807e: mov r9, qword ptr [rbp - 0x78]
    r9 = v6875;

    // 0x180588082: add r8, r9
    r8 = t360;

    // 0x180588085: sub r9, rcx
    r9 = t361;

    // 0x180588088: sub r9, rax
    r9 = t362;

    // 0x180588095: add r10, r9
    r10 = t363;

    // 0x180588098: mov r11, qword ptr [rbp - 0xb8]
    r11 = v9486;

    // 0x18058809f: sub r11, rcx
    r11 = t364;

    // 0x1805880a2: mov r9, qword ptr [rbp - 0x18]
    r9 = v9345;

    // 0x1805880a6: imul r10, r9
    r10 = v10533;

    // 0x1805880aa: sub r11, rax
    r11 = t365;

    // 0x1805880ad: sub r11, r10
    r11 = t366;

    // 0x1805880ba: add rcx, r11
    rcx = t367;

    // 0x1805880bd: add rax, rdx
    rax = t368;

    // 0x1805880c0: add rax, r10
    rax = t369;

    // 0x1805880cd: add rdx, rax
    rdx = t370;

    // 0x1805880d0: mov r11, qword ptr [rbp - 0x80]
    r11 = v7781;

    // 0x1805880d8: add rdx, rcx
    rdx = v10601;

    // 0x1805880f0: add rax, qword ptr [rbp - 0xf0]
    rax = t371;

    // 0x180588109: add rax, rdi
    rax = t372;

    // 0x18058810c: imul rax, rbx
    rax = t373;

    // 0x180588110: sub rdi, rax
    rdi = t374;

    // 0x18058811d: add rcx, rdi
    rcx = t375;

    // 0x180588120: imul rcx, r15
    rcx = t376;

    // 0x180588124: sub rdi, rcx
    rdi = t377;

    // 0x180588131: add rdx, rdi
    rdx = t378;

    // 0x180588134: imul rdx, r9
    rdx = v10709;

    // 0x180588138: sub rdi, rdx
    rdi = t379;

    // 0x180588145: add r9, rdi
    r9 = t380;

    // 0x180588148: imul r9, qword ptr [rbp - 0x68]
    r9 = 0x0;

    // 0x18058814d: sub rdi, r9
    rdi = v10721;

    // 0x18058815a: add r10, rdi
    r10 = t381;

    // 0x18058815d: imul r10, qword ptr [rbp - 0x20]
    r10 = 0x0;

    // 0x180588162: sub rdi, r10
    rdi = v10743;

    // 0x180588165: add rdi, rsi
    rdi = t382;

    // 0x180588168: imul rdi, r11
    rdi = 0x0;

    // 0x18058816c: add r8, rax
    r8 = t383;

    // 0x18058816f: add r8, rcx
    r8 = t384;

    // 0x180588172: add r8, rdx
    r8 = t385;

    // 0x180588175: add r8, r9
    r8 = v10801;

    // 0x180588178: add r8, r10
    r8 = v10809;

    // 0x18058817b: add r8, rdi
    r8 = v10817;

    // 0x180588188: add rax, r8
    rax = t386;

    // 0x18058818b: add rax, qword ptr [rbp - 0x28]
    rax = t387;

    // 0x180588196: pop rbp
    rbp = v6130;
    rsp = 0x7fff001fee38;

    // 0x1803efbe5: mov rbp, qword ptr [r12 + 0x198]
    rbp = v10615;

    // 0x1803efbed: mov rax, qword ptr [r12 + 0x78]
    rax = v9687;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t395;
    *(uint8_t*)0x7fff001fee7e = t396;
    *(uint8_t*)0x7fff001fee7d = t397;
    *(uint8_t*)0x7fff001fee7c = t398;
    *(uint8_t*)0x7fff001fee7b = t399;
    *(uint8_t*)0x7fff001fee7a = t400;
    *(uint8_t*)0x7fff001fee79 = t401;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t402;
    *(uint8_t*)0x7fff001fee26 = t403;
    *(uint8_t*)0x7fff001fee25 = t404;
    *(uint8_t*)0x7fff001fee24 = t405;
    *(uint8_t*)0x7fff001fee23 = t406;
    *(uint8_t*)0x7fff001fee22 = t407;
    *(uint8_t*)0x7fff001fee21 = t408;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t409;
    *(uint8_t*)0x7fff001feebe = t410;
    *(uint8_t*)0x7fff001feebd = t411;
    *(uint8_t*)0x7fff001feebc = t412;
    *(uint8_t*)0x7fff001feebb = t413;
    *(uint8_t*)0x7fff001feeba = t414;
    *(uint8_t*)0x7fff001feeb9 = t415;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t416;
    *(uint8_t*)0x7fff001feec6 = t417;
    *(uint8_t*)0x7fff001feec5 = t418;
    *(uint8_t*)0x7fff001feec4 = t419;
    *(uint8_t*)0x7fff001feec3 = t420;
    *(uint8_t*)0x7fff001feec2 = t421;
    *(uint8_t*)0x7fff001feec1 = t422;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t423;
    *(uint8_t*)0x7fff001feee6 = t424;
    *(uint8_t*)0x7fff001feee5 = t425;
    *(uint8_t*)0x7fff001feee4 = t426;
    *(uint8_t*)0x7fff001feee3 = t427;
    *(uint8_t*)0x7fff001feee2 = t428;
    *(uint8_t*)0x7fff001feee1 = t429;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t430;
    *(uint8_t*)0x7fff001feefe = t431;
    *(uint8_t*)0x7fff001feefd = t432;
    *(uint8_t*)0x7fff001feefc = t433;
    *(uint8_t*)0x7fff001feefb = t434;
    *(uint8_t*)0x7fff001feefa = t435;
    *(uint8_t*)0x7fff001feef9 = t436;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t437;
    *(uint8_t*)0x7fff001fef0e = t438;
    *(uint8_t*)0x7fff001fef0d = t439;
    *(uint8_t*)0x7fff001fef0c = t440;
    *(uint8_t*)0x7fff001fef0b = t441;
    *(uint8_t*)0x7fff001fef0a = t442;
    *(uint8_t*)0x7fff001fef09 = t443;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t444;
    *(uint8_t*)0x7fff001fef36 = t445;
    *(uint8_t*)0x7fff001fef35 = t446;
    *(uint8_t*)0x7fff001fef34 = t447;
    *(uint8_t*)0x7fff001fef33 = t448;
    *(uint8_t*)0x7fff001fef32 = t449;
    *(uint8_t*)0x7fff001fef31 = t450;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t451;
    *(uint8_t*)0x7fff001fef66 = t452;
    *(uint8_t*)0x7fff001fef65 = t453;
    *(uint8_t*)0x7fff001fef64 = t454;
    *(uint8_t*)0x7fff001fef63 = t455;
    *(uint8_t*)0x7fff001fef62 = t456;
    *(uint8_t*)0x7fff001fef61 = t457;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t458;
    *(uint8_t*)0x7fff001fef7e = t459;
    *(uint8_t*)0x7fff001fef7d = t460;
    *(uint8_t*)0x7fff001fef7c = t461;
    *(uint8_t*)0x7fff001fef7b = t462;
    *(uint8_t*)0x7fff001fef7a = t463;
    *(uint8_t*)0x7fff001fef79 = t464;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t465;
    *(uint8_t*)0x7fff001fefbe = t466;
    *(uint8_t*)0x7fff001fefbd = t467;
    *(uint8_t*)0x7fff001fefbc = t468;
    *(uint8_t*)0x7fff001fefbb = t469;
    *(uint8_t*)0x7fff001fefba = t470;
    *(uint8_t*)0x7fff001fefb9 = t471;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803e7176: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180991d6e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180991d7f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b01b85: push rbp
    *(uint8_t*)0x7fff001fee37 = t465;
    *(uint8_t*)0x7fff001fee36 = t466;
    *(uint8_t*)0x7fff001fee35 = t467;
    *(uint8_t*)0x7fff001fee34 = t468;
    *(uint8_t*)0x7fff001fee33 = t469;
    *(uint8_t*)0x7fff001fee32 = t470;
    *(uint8_t*)0x7fff001fee31 = t471;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b01bba: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x72eb7735caaeff47;

    // 0x180b01bce: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x72eb7735caaeff48;

    // 0x180b01bfa: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2872;

    // 0x180b01c0d: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0xdd28c534;

    // 0x180b01d35: cmp r9, rax
    *(bytes<0>*)<sym> = t472;

    // 0x180b01d40: and ecx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x180b01d46: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t474;
    *(uint8_t*)0x7fff001fee26 = t475;
    *(uint8_t*)0x7fff001fee25 = t476;
    *(uint8_t*)0x7fff001fee24 = t477;
    *(uint8_t*)0x7fff001fee23 = t478;
    *(uint8_t*)0x7fff001fee22 = t479;
    *(uint8_t*)0x7fff001fee21 = t480;
    *(uint64_t*)0x7fff001fee20 = v3264;

    // 0x180b01d50: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t481;
    *(uint8_t*)0x7fff001fedd6 = t482;
    *(uint8_t*)0x7fff001fedd5 = t483;
    *(uint8_t*)0x7fff001fedd4 = t484;
    *(uint8_t*)0x7fff001fedd3 = t485;
    *(uint8_t*)0x7fff001fedd2 = t486;
    *(uint8_t*)0x7fff001fedd1 = t487;
    *(uint64_t*)0x7fff001fedd0 = v3281;

    // 0x180b01d69: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf861941eabf9c44a;

    // 0x180b01d7e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf861941eabf9c449;

    // 0x180b01dee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7d8065f12b73f7d3;

    // 0x180b01df7: mov dword ptr [rbp - 0x24], edx
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x180b01e26: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v3430;

    // 0x180b01e3a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xca90a5006e8d64da;

    // 0x180b01e7e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xecabda62c2a663e4;

    // 0x180b01e84: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3640;

    // 0x180b01eac: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t488;
    *(uint8_t*)0x7fff001fed6e = t489;
    *(uint8_t*)0x7fff001fed6d = t490;
    *(uint8_t*)0x7fff001fed6c = t491;
    *(uint8_t*)0x7fff001fed6b = t492;
    *(uint8_t*)0x7fff001fed6a = t493;
    *(uint8_t*)0x7fff001fed69 = t494;
    *(uint64_t*)0x7fff001fed68 = v3672;

    // 0x180b01ef5: imul ecx, dword ptr [r15 + 0xf0]
    *(bytes<0>*)<sym> = t495;

    // 0x180b01efd: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180b01f01: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t496;
    *(uint8_t*)0x7fff001fed5e = t497;
    *(uint8_t*)0x7fff001fed5d = t498;
    *(uint8_t*)0x7fff001fed5c = t499;
    *(uint8_t*)0x7fff001fed5b = t500;
    *(uint8_t*)0x7fff001fed5a = t501;
    *(uint8_t*)0x7fff001fed59 = t502;
    *(uint64_t*)0x7fff001fed58 = v3766;

    // 0x180b01f18: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3794;

    // 0x180b01f2c: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3817;

    // 0x180b01fe2: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4023;

    // 0x180b01fef: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4040;

    // 0x180b02000: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t503;
    *(uint8_t*)0x7fff001fedde = t504;
    *(uint8_t*)0x7fff001feddd = t505;
    *(uint8_t*)0x7fff001feddc = t506;
    *(uint8_t*)0x7fff001feddb = t507;
    *(uint8_t*)0x7fff001fedda = t508;
    *(uint8_t*)0x7fff001fedd9 = t509;
    *(uint64_t*)0x7fff001fedd8 = v4062;

    // 0x180b0205e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf7b27de57c676be;

    // 0x180b02072: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4193;

    // 0x180b020a8: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t510;
    *(uint8_t*)0x7fff001fed8e = t511;
    *(uint8_t*)0x7fff001fed8d = t512;
    *(uint8_t*)0x7fff001fed8c = t513;
    *(uint8_t*)0x7fff001fed8b = t514;
    *(uint8_t*)0x7fff001fed8a = t515;
    *(uint8_t*)0x7fff001fed89 = t516;
    *(uint64_t*)0x7fff001fed88 = v4271;

    // 0x180b020d3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x242ffdce3e076cef;

    // 0x180b020e4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x242ffdce3e076cf0;

    // 0x180b020e7: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x180b0215c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4472;

    // 0x180b02170: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3215;

    // 0x180b021a3: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4563;

    // 0x180b021c3: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4610;

    // 0x180b02203: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4680;

    // 0x180b0220b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t517;
    *(uint8_t*)0x7fff001fedc6 = t518;
    *(uint8_t*)0x7fff001fedc5 = t519;
    *(uint8_t*)0x7fff001fedc4 = t520;
    *(uint8_t*)0x7fff001fedc3 = t521;
    *(uint8_t*)0x7fff001fedc2 = t522;
    *(uint8_t*)0x7fff001fedc1 = t523;
    *(uint64_t*)0x7fff001fedc0 = v4693;

    // 0x180b02216: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t524;
    *(uint8_t*)0x7fff001fedbe = t525;
    *(uint8_t*)0x7fff001fedbd = t526;
    *(uint8_t*)0x7fff001fedbc = t527;
    *(uint8_t*)0x7fff001fedbb = t528;
    *(uint8_t*)0x7fff001fedba = t529;
    *(uint8_t*)0x7fff001fedb9 = t530;
    *(uint64_t*)0x7fff001fedb8 = v4706;

    // 0x180b02221: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4719;

    // 0x180b0222f: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4732;

    // 0x180b02248: mov dword ptr [rcx + r15], r14d
    *(uint32_t*)0x7fff001fed4c = 0xdd28c534;

    // 0x180b02266: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4785;

    // 0x180b02349: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5060;

    // 0x180b023c8: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4908;

    // 0x180b024c7: mov qword ptr [r9], r12
    *(uint8_t*)0x7fff001fee47 = t531;
    *(uint8_t*)0x7fff001fee46 = t532;
    *(uint8_t*)0x7fff001fee45 = t533;
    *(uint8_t*)0x7fff001fee44 = t534;
    *(uint8_t*)0x7fff001fee43 = t535;
    *(uint8_t*)0x7fff001fee42 = t536;
    *(uint8_t*)0x7fff001fee41 = t537;
    *(uint64_t*)0x7fff001fee40 = v5135;

    // 0x180b024ca: mov qword ptr [r9 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t538;
    *(uint8_t*)0x7fff001fee7e = t539;
    *(uint8_t*)0x7fff001fee7d = t540;
    *(uint8_t*)0x7fff001fee7c = t541;
    *(uint8_t*)0x7fff001fee7b = t542;
    *(uint8_t*)0x7fff001fee7a = t543;
    *(uint8_t*)0x7fff001fee79 = t544;
    *(uint64_t*)0x7fff001fee78 = v5278;

    // 0x180b024ce: mov qword ptr [r9 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t545;
    *(uint8_t*)0x7fff001feebe = t546;
    *(uint8_t*)0x7fff001feebd = t547;
    *(uint8_t*)0x7fff001feebc = t548;
    *(uint8_t*)0x7fff001feebb = t549;
    *(uint8_t*)0x7fff001feeba = t550;
    *(uint8_t*)0x7fff001feeb9 = t551;
    *(uint64_t*)0x7fff001feeb8 = v5347;

    // 0x180b024d2: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t552;
    *(uint8_t*)0x7fff001feec6 = t553;
    *(uint8_t*)0x7fff001feec5 = t554;
    *(uint8_t*)0x7fff001feec4 = t555;
    *(uint8_t*)0x7fff001feec3 = t556;
    *(uint8_t*)0x7fff001feec2 = t557;
    *(uint8_t*)0x7fff001feec1 = t558;
    *(uint64_t*)0x7fff001feec0 = v5465;

    // 0x180b024f5: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t559;
    *(uint8_t*)0x7fff001fefb6 = t560;
    *(uint8_t*)0x7fff001fefb5 = t561;
    *(uint8_t*)0x7fff001fefb4 = t562;
    *(uint8_t*)0x7fff001fefb3 = t563;
    *(uint8_t*)0x7fff001fefb2 = t564;
    *(uint8_t*)0x7fff001fefb1 = t565;
    *(uint64_t*)0x7fff001fefb0 = v5615;

    // 0x180b02522: mov qword ptr [r9 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v5644;

    // 0x180b02529: mov qword ptr [r9 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v5657;

    // 0x180b02568: mov qword ptr [r9 + 0x190], rsi
    *(uint64_t*)0x7fff001fefd0 = v5730;

    // 0x180b025ce: mov qword ptr [r9 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v5845;

    // 0x1803f17a4: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x1803f17a9;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t573;
    *(uint8_t*)0x7fff001fee4e = t574;
    *(uint8_t*)0x7fff001fee4d = t575;
    *(uint8_t*)0x7fff001fee4c = t576;
    *(uint8_t*)0x7fff001fee4b = t577;
    *(uint8_t*)0x7fff001fee4a = t578;
    *(uint8_t*)0x7fff001fee49 = t579;
    *(uint64_t*)0x7fff001fee48 = v6074;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t580;
    *(uint8_t*)0x7fff001fee36 = t581;
    *(uint8_t*)0x7fff001fee35 = t582;
    *(uint8_t*)0x7fff001fee34 = t583;
    *(uint8_t*)0x7fff001fee33 = t584;
    *(uint8_t*)0x7fff001fee32 = t585;
    *(uint8_t*)0x7fff001fee31 = t586;
    *(uint64_t*)0x7fff001fee30 = v6128;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6192;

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
    *(uint8_t*)0x7fff001fee7f = t587;
    *(uint8_t*)0x7fff001fee7e = t588;
    *(uint8_t*)0x7fff001fee7d = t589;
    *(uint8_t*)0x7fff001fee7c = t590;
    *(uint8_t*)0x7fff001fee7b = t591;
    *(uint8_t*)0x7fff001fee7a = t592;
    *(uint8_t*)0x7fff001fee79 = t593;
    *(uint64_t*)0x7fff001fee78 = v6080;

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
    *(uint8_t*)0x7fff001fee2f = t594;
    *(uint8_t*)0x7fff001fee2e = t595;
    *(uint8_t*)0x7fff001fee2d = t596;
    *(uint8_t*)0x7fff001fee2c = t597;
    *(uint8_t*)0x7fff001fee2b = t598;
    *(uint8_t*)0x7fff001fee2a = t599;
    *(uint8_t*)0x7fff001fee29 = t600;
    *(uint64_t*)0x7fff001fee28 = v6206;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t601;
    *(uint8_t*)0x7fff001fee26 = t602;
    *(uint8_t*)0x7fff001fee25 = t603;
    *(uint8_t*)0x7fff001fee24 = t604;
    *(uint8_t*)0x7fff001fee23 = t605;
    *(uint8_t*)0x7fff001fee22 = t606;
    *(uint8_t*)0x7fff001fee21 = t607;
    *(uint64_t*)0x7fff001fee20 = v6108;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6317;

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
    *(uint64_t*)0x7fff001feeb8 = v6140;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t608;
    *(uint8_t*)0x7fff001feec6 = t609;
    *(uint8_t*)0x7fff001feec5 = t610;
    *(uint8_t*)0x7fff001feec4 = t611;
    *(uint8_t*)0x7fff001feec3 = t612;
    *(uint8_t*)0x7fff001feec2 = t613;
    *(uint8_t*)0x7fff001feec1 = t614;
    *(uint64_t*)0x7fff001feec0 = v6090;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6141;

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
    *(uint8_t*)0x7fff001feee7 = t615;
    *(uint8_t*)0x7fff001feee6 = t616;
    *(uint8_t*)0x7fff001feee5 = t617;
    *(uint8_t*)0x7fff001feee4 = t618;
    *(uint8_t*)0x7fff001feee3 = t619;
    *(uint8_t*)0x7fff001feee2 = t620;
    *(uint8_t*)0x7fff001feee1 = t621;
    *(uint64_t*)0x7fff001feee0 = v6096;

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
    *(uint8_t*)0x7fff001feeff = t622;
    *(uint8_t*)0x7fff001feefe = t623;
    *(uint8_t*)0x7fff001feefd = t624;
    *(uint8_t*)0x7fff001feefc = t625;
    *(uint8_t*)0x7fff001feefb = t626;
    *(uint8_t*)0x7fff001feefa = t627;
    *(uint8_t*)0x7fff001feef9 = t628;
    *(uint64_t*)0x7fff001feef8 = v6100;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t629;
    *(uint8_t*)0x7fff001fee36 = t630;
    *(uint8_t*)0x7fff001fee35 = t631;
    *(uint8_t*)0x7fff001fee34 = t632;
    *(uint8_t*)0x7fff001fee33 = t633;
    *(uint8_t*)0x7fff001fee32 = t634;
    *(uint8_t*)0x7fff001fee31 = t635;
    *(uint64_t*)0x7fff001fee30 = v6333;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6481;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t636;
    *(uint8_t*)0x7fff001fef0e = t637;
    *(uint8_t*)0x7fff001fef0d = t638;
    *(uint8_t*)0x7fff001fef0c = t639;
    *(uint8_t*)0x7fff001fef0b = t640;
    *(uint8_t*)0x7fff001fef0a = t641;
    *(uint8_t*)0x7fff001fef09 = t642;
    *(uint64_t*)0x7fff001fef08 = v6102;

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
    *(uint8_t*)0x7fff001fef37 = t643;
    *(uint8_t*)0x7fff001fef36 = t644;
    *(uint8_t*)0x7fff001fef35 = t645;
    *(uint8_t*)0x7fff001fef34 = t646;
    *(uint8_t*)0x7fff001fef33 = t647;
    *(uint8_t*)0x7fff001fef32 = t648;
    *(uint8_t*)0x7fff001fef31 = t649;
    *(uint64_t*)0x7fff001fef30 = v6330;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6110;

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
    *(uint8_t*)0x7fff001fef67 = t650;
    *(uint8_t*)0x7fff001fef66 = t651;
    *(uint8_t*)0x7fff001fef65 = t652;
    *(uint8_t*)0x7fff001fef64 = t653;
    *(uint8_t*)0x7fff001fef63 = t654;
    *(uint8_t*)0x7fff001fef62 = t655;
    *(uint8_t*)0x7fff001fef61 = t656;
    *(uint64_t*)0x7fff001fef60 = v6116;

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
    *(uint8_t*)0x7fff001fef7f = t657;
    *(uint8_t*)0x7fff001fef7e = t658;
    *(uint8_t*)0x7fff001fef7d = t659;
    *(uint8_t*)0x7fff001fef7c = t660;
    *(uint8_t*)0x7fff001fef7b = t661;
    *(uint8_t*)0x7fff001fef7a = t662;
    *(uint8_t*)0x7fff001fef79 = t663;
    *(uint64_t*)0x7fff001fef78 = v6120;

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
    *(uint8_t*)0x7fff001fefb7 = t664;
    *(uint8_t*)0x7fff001fefb6 = t665;
    *(uint8_t*)0x7fff001fefb5 = t666;
    *(uint8_t*)0x7fff001fefb4 = t667;
    *(uint8_t*)0x7fff001fefb3 = t668;
    *(uint8_t*)0x7fff001fefb2 = t669;
    *(uint8_t*)0x7fff001fefb1 = t670;
    *(uint64_t*)0x7fff001fefb0 = v6494;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t671;
    *(uint8_t*)0x7fff001fefbe = t672;
    *(uint8_t*)0x7fff001fefbd = t673;
    *(uint8_t*)0x7fff001fefbc = t674;
    *(uint8_t*)0x7fff001fefbb = t675;
    *(uint8_t*)0x7fff001fefba = t676;
    *(uint8_t*)0x7fff001fefb9 = t677;
    *(uint64_t*)0x7fff001fefb8 = v6130;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0xff;
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xff;
    *(uint64_t*)0x7fff001fefd0 = v6134;

    // 0x1803f17b3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6760;

    // 0x180f13d8e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v6793;

    // 0x180f13d9f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6814;

    // 0x18058744d: push rbp
    *(uint8_t*)0x7fff001fee37 = t671;
    *(uint8_t*)0x7fff001fee36 = t672;
    *(uint8_t*)0x7fff001fee35 = t673;
    *(uint8_t*)0x7fff001fee34 = t674;
    *(uint8_t*)0x7fff001fee33 = t675;
    *(uint8_t*)0x7fff001fee32 = t676;
    *(uint8_t*)0x7fff001fee31 = t677;
    *(uint64_t*)0x7fff001fee30 = v6130;

    // 0x18058747e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5d0a8f9ad1722d74;

    // 0x180587487: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6905;

    // 0x1805874be: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xffd4120ec1eb890e;

    // 0x1805874cd: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t678;
    *(uint8_t*)0x7fff001fed16 = t679;
    *(uint8_t*)0x7fff001fed15 = t680;
    *(uint8_t*)0x7fff001fed14 = t681;
    *(uint8_t*)0x7fff001fed13 = t682;
    *(uint8_t*)0x7fff001fed12 = t683;
    *(uint8_t*)0x7fff001fed11 = t684;
    *(uint64_t*)0x7fff001fed10 = v6973;

    // 0x1805874ed: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7032;

    // 0x1805874fb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8ae00f09a32a735;

    // 0x18058750e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8ae00f09a32a736;

    // 0x180587514: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x18058757f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf278670eff32740;

    // 0x180587586: mov byte ptr [rbp - 9], r8b
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x180587594: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v6875;

    // 0x1805875c7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc66881ca3b0613fd;

    // 0x18058760b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd4762aed9eee6a06;

    // 0x18058761a: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180587686: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7499;

    // 0x18058768d: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7014;

    // 0x1805876a4: cmp rsi, rcx
    *(bytes<0>*)<sym> = t685;

    // 0x1805876aa: mov byte ptr [rbp - 6], al
    *(uint8_t*)0x7fff001fee2a = t686;
    *(uint8_t*)0x7fff001fee2a = t686;

    // 0x1805876dc: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t687;
    *(uint8_t*)0x7fff001fee0e = t688;
    *(uint8_t*)0x7fff001fee0d = t689;
    *(uint8_t*)0x7fff001fee0c = t690;
    *(uint8_t*)0x7fff001fee0b = t691;
    *(uint8_t*)0x7fff001fee0a = t692;
    *(uint8_t*)0x7fff001fee09 = t693;
    *(uint64_t*)0x7fff001fee08 = v7477;

    // 0x1805876ec: cmp r8, rcx
    *(bytes<0>*)<sym> = t694;

    // 0x1805876f6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7646;

    // 0x180587729: mov ecx, eax
    *(bytes<0>*)<sym> = t695;

    // 0x18058773e: cmp r8, rsi
    *(bytes<0>*)<sym> = t696;

    // 0x180587744: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xac;
    *(uint8_t*)0x7fff001fedc6 = 0xb2;
    *(uint8_t*)0x7fff001fedc5 = 0xc4;
    *(uint8_t*)0x7fff001fedc4 = 0xb1;
    *(uint8_t*)0x7fff001fedc3 = 0x52;
    *(uint8_t*)0x7fff001fedc2 = 0x2e;
    *(uint8_t*)0x7fff001fedc1 = 0xc0;
    *(uint64_t*)0x7fff001fedc0 = v6877;

    // 0x180587754: mov dword ptr [rbp - 0x44], edi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t697;
    *(uint32_t*)0x7fff001fedec = t698;

    // 0x180587760: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7781;

    // 0x18058776e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7808;

    // 0x180587775: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7821;

    // 0x18058777f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7839;

    // 0x180587845: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t699;
    *(uint8_t*)0x7fff001fed4e = t700;
    *(uint8_t*)0x7fff001fed4d = t701;
    *(uint8_t*)0x7fff001fed4c = t702;
    *(uint8_t*)0x7fff001fed4b = t703;
    *(uint8_t*)0x7fff001fed4a = t704;
    *(uint8_t*)0x7fff001fed49 = t705;
    *(uint64_t*)0x7fff001fed48 = v8050;

    // 0x180587859: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x30;
    *(uint8_t*)0x7fff001fed56 = 0xfc;
    *(uint8_t*)0x7fff001fed55 = 0xc;
    *(uint8_t*)0x7fff001fed54 = 0x30;
    *(uint8_t*)0x7fff001fed53 = 0x36;
    *(uint8_t*)0x7fff001fed52 = 0x6b;
    *(uint8_t*)0x7fff001fed51 = 0xec;
    *(uint64_t*)0x7fff001fed50 = v8067;

    // 0x180587875: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x80;
    *(uint8_t*)0x7fff001fed62 = 0x3f;
    *(uint8_t*)0x7fff001fed61 = 0x8;
    *(uint64_t*)0x7fff001fed60 = v8097;

    // 0x180587884: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t706;
    *(uint8_t*)0x7fff001fed5e = t707;
    *(uint8_t*)0x7fff001fed5d = t708;
    *(uint8_t*)0x7fff001fed5c = t709;
    *(uint8_t*)0x7fff001fed5b = t710;
    *(uint8_t*)0x7fff001fed5a = t711;
    *(uint8_t*)0x7fff001fed59 = t712;
    *(uint64_t*)0x7fff001fed58 = v8116;

    // 0x180587891: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t713;
    *(uint8_t*)0x7fff001fed2e = t714;
    *(uint8_t*)0x7fff001fed2d = t715;
    *(uint8_t*)0x7fff001fed2c = t716;
    *(uint8_t*)0x7fff001fed2b = t717;
    *(uint8_t*)0x7fff001fed2a = t718;
    *(uint8_t*)0x7fff001fed29 = t719;
    *(uint64_t*)0x7fff001fed28 = v8137;

    // 0x1805878b4: cmp rdi, rcx
    *(bytes<0>*)<sym> = t720;

    // 0x1805878ba: mov dword ptr [rbp - 0x40], edx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t721;

    // 0x1805878c7: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t722;
    *(uint8_t*)0x7fff001fed6e = t723;
    *(uint8_t*)0x7fff001fed6d = t724;
    *(uint8_t*)0x7fff001fed6c = t725;
    *(uint8_t*)0x7fff001fed6b = t726;
    *(uint8_t*)0x7fff001fed6a = t727;
    *(uint8_t*)0x7fff001fed69 = t728;
    *(uint64_t*)0x7fff001fed68 = v7899;

    // 0x1805878fd: cmp r8, rcx
    *(bytes<0>*)<sym> = t729;

    // 0x180587904: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = t730;
    *(uint8_t*)0x7fff001fee2b = t730;

    // 0x180587937: mov esi, r11d
    *(bytes<0>*)<sym> = t731;

    // 0x180587949: cmp r8, rax
    *(bytes<0>*)<sym> = t732;

    // 0x18058794f: mov edx, ecx
    *(bytes<0>*)<sym> = t733;

    // 0x180587951: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = t734;
    *(uint32_t*)0x7fff001fedf4 = t733;

    // 0x1805879ac: movzx ecx, sil
    *(bytes<0>*)<sym> = t735;
    *(bytes<0>*)<sym> = t736;

    // 0x1805879b0: and ecx, edx
    *(bytes<0>*)<sym> = t737;

    // 0x1805879b2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t738;
    *(uint8_t*)0x7fff001fed76 = t739;
    *(uint8_t*)0x7fff001fed75 = t740;
    *(uint8_t*)0x7fff001fed74 = t741;
    *(uint8_t*)0x7fff001fed73 = t742;
    *(uint8_t*)0x7fff001fed72 = t743;
    *(uint8_t*)0x7fff001fed71 = t744;
    *(uint64_t*)0x7fff001fed70 = v8487;

    // 0x1805879ca: cmp r11, rcx
    *(bytes<0>*)<sym> = t745;

    // 0x1805879d0: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = t746;
    *(uint8_t*)0x7fff001fee2d = t746;

    // 0x180587a0c: cmp r8, rcx
    *(bytes<0>*)<sym> = t747;

    // 0x180587a13: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t748;
    *(uint8_t*)0x7fff001fee2c = t748;

    // 0x180587a46: mov esi, r10d
    *(bytes<0>*)<sym> = t749;

    // 0x180587a56: cmp r8, rax
    *(bytes<0>*)<sym> = t750;

    // 0x180587a5c: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t751;
    *(uint8_t*)0x7fff001fee2e = t751;

    // 0x180587a5f: movzx r11d, bl
    *(bytes<0>*)<sym> = t752;
    *(bytes<0>*)<sym> = t753;

    // 0x180587abe: movzx ecx, sil
    *(bytes<0>*)<sym> = t754;
    *(bytes<0>*)<sym> = t755;

    // 0x180587ac6: and ecx, edx
    *(bytes<0>*)<sym> = t756;

    // 0x180587ac8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t757;
    *(uint8_t*)0x7fff001fedde = t758;
    *(uint8_t*)0x7fff001feddd = t759;
    *(uint8_t*)0x7fff001feddc = t760;
    *(uint8_t*)0x7fff001feddb = t761;
    *(uint8_t*)0x7fff001fedda = t762;
    *(uint8_t*)0x7fff001fedd9 = t763;
    *(uint64_t*)0x7fff001fedd8 = v8810;

    // 0x180587aea: cmp r15, rcx
    *(bytes<0>*)<sym> = t764;

    // 0x180587af1: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t765;
    *(uint8_t*)0x7fff001fee2f = t765;

    // 0x180587b30: cmp r8, rcx
    *(bytes<0>*)<sym> = t766;

    // 0x180587b37: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t767;

    // 0x180587b69: mov r8d, r15d
    *(bytes<0>*)<sym> = t768;

    // 0x180587b81: cmp r12, rcx
    *(bytes<0>*)<sym> = t769;

    // 0x180587b87: mov r15d, edx
    *(bytes<0>*)<sym> = t770;

    // 0x180587b8a: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = t771;
    *(uint32_t*)0x7fff001fedfc = t770;

    // 0x180587baf: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v8973;

    // 0x180587bb6: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0xe4;
    *(uint8_t*)0x7fff001feda6 = 0xb4;
    *(uint8_t*)0x7fff001feda5 = 0x25;
    *(uint8_t*)0x7fff001feda4 = 0x58;
    *(uint8_t*)0x7fff001feda3 = 0x8a;
    *(uint8_t*)0x7fff001feda2 = 0xad;
    *(uint8_t*)0x7fff001feda1 = 0xb3;
    *(uint64_t*)0x7fff001feda0 = v9104;

    // 0x180587bc4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t772;
    *(uint8_t*)0x7fff001fedae = t773;
    *(uint8_t*)0x7fff001fedad = t774;
    *(uint8_t*)0x7fff001fedac = t775;
    *(uint8_t*)0x7fff001fedab = t776;
    *(uint8_t*)0x7fff001fedaa = t777;
    *(uint8_t*)0x7fff001feda9 = t778;
    *(uint64_t*)0x7fff001feda8 = v9117;

    // 0x180587bd2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t779;
    *(uint8_t*)0x7fff001fed96 = t780;
    *(uint8_t*)0x7fff001fed95 = t781;
    *(uint8_t*)0x7fff001fed94 = t782;
    *(uint8_t*)0x7fff001fed93 = t783;
    *(uint8_t*)0x7fff001fed92 = t784;
    *(uint8_t*)0x7fff001fed91 = t785;
    *(uint64_t*)0x7fff001fed90 = v9130;

    // 0x180587be0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9143;

    // 0x180587bee: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9156;

    // 0x180587c07: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9173;

    // 0x180587c18: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t786;
    *(uint8_t*)0x7fff001fed46 = t787;
    *(uint8_t*)0x7fff001fed45 = t788;
    *(uint8_t*)0x7fff001fed44 = t789;
    *(uint8_t*)0x7fff001fed43 = t790;
    *(uint8_t*)0x7fff001fed42 = t791;
    *(uint8_t*)0x7fff001fed41 = t792;
    *(uint64_t*)0x7fff001fed40 = v9197;

    // 0x180587c35: movzx eax, r8b
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t794;

    // 0x180587c39: and eax, r15d
    *(bytes<0>*)<sym> = t795;

    // 0x180587c3c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t796;
    *(uint8_t*)0x7fff001fede6 = t797;
    *(uint8_t*)0x7fff001fede5 = t798;
    *(uint8_t*)0x7fff001fede4 = t799;
    *(uint8_t*)0x7fff001fede3 = t800;
    *(uint8_t*)0x7fff001fede2 = t801;
    *(uint8_t*)0x7fff001fede1 = t802;
    *(uint64_t*)0x7fff001fede0 = v9248;

    // 0x180587c81: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9345;

    // 0x180587d0e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t803;
    *(uint8_t*)0x7fff001fed7e = t804;
    *(uint8_t*)0x7fff001fed7d = t805;
    *(uint8_t*)0x7fff001fed7c = t806;
    *(uint8_t*)0x7fff001fed7b = t807;
    *(uint8_t*)0x7fff001fed7a = t808;
    *(uint8_t*)0x7fff001fed79 = t809;
    *(uint64_t*)0x7fff001fed78 = v9486;

    // 0x180587d60: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t810;
    *(uint8_t*)0x7fff001fee0e = t811;
    *(uint8_t*)0x7fff001fee0d = t812;
    *(uint8_t*)0x7fff001fee0c = t813;
    *(uint8_t*)0x7fff001fee0b = t814;
    *(uint8_t*)0x7fff001fee0a = t815;
    *(uint8_t*)0x7fff001fee09 = t816;
    *(uint64_t*)0x7fff001fee08 = v9598;

    // 0x180587d68: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t810;
    *(uint8_t*)0x7fff001fee46 = t811;
    *(uint8_t*)0x7fff001fee45 = t812;
    *(uint8_t*)0x7fff001fee44 = t813;
    *(uint8_t*)0x7fff001fee43 = t814;
    *(uint8_t*)0x7fff001fee42 = t815;
    *(uint8_t*)0x7fff001fee41 = t816;
    *(uint64_t*)0x7fff001fee40 = v9598;

    // 0x180587d72: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t817;
    *(uint8_t*)0x7fff001fee7e = t818;
    *(uint8_t*)0x7fff001fee7d = t819;
    *(uint8_t*)0x7fff001fee7c = t820;
    *(uint8_t*)0x7fff001fee7b = t821;
    *(uint8_t*)0x7fff001fee7a = t822;
    *(uint8_t*)0x7fff001fee79 = t823;
    *(uint64_t*)0x7fff001fee78 = v9630;

    // 0x180587db7: mov qword ptr [rdi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0xe;
    *(uint64_t*)0x7fff001feeb8 = v9687;

    // 0x180587e2c: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t824;
    *(uint8_t*)0x7fff001feec6 = t825;
    *(uint8_t*)0x7fff001feec5 = t826;
    *(uint8_t*)0x7fff001feec4 = t827;
    *(uint8_t*)0x7fff001feec3 = t828;
    *(uint8_t*)0x7fff001feec2 = t829;
    *(uint8_t*)0x7fff001feec1 = t830;
    *(uint64_t*)0x7fff001feec0 = v9795;

    // 0x180587e77: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t831;
    *(uint8_t*)0x7fff001fefb6 = t832;
    *(uint8_t*)0x7fff001fefb5 = t833;
    *(uint8_t*)0x7fff001fefb4 = t834;
    *(uint8_t*)0x7fff001fefb3 = t835;
    *(uint8_t*)0x7fff001fefb2 = t836;
    *(uint8_t*)0x7fff001fefb1 = t837;
    *(uint64_t*)0x7fff001fefb0 = v9908;

    // 0x180587ea0: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t838;
    *(uint8_t*)0x7fff001fefbe = t839;
    *(uint8_t*)0x7fff001fefbd = t840;
    *(uint8_t*)0x7fff001fefbc = t841;
    *(uint8_t*)0x7fff001fefbb = t842;
    *(uint8_t*)0x7fff001fefba = t843;
    *(uint8_t*)0x7fff001fefb9 = t844;
    *(uint64_t*)0x7fff001fefb8 = v9964;

    // 0x180587ee4: mov eax, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t733;

    // 0x180587eea: movzx eax, al
    *(bytes<0>*)<sym> = t845;
    *(bytes<0>*)<sym> = t846;

    // 0x180587eed: mov esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t721;

    // 0x180587ef0: and esi, eax
    *(bytes<0>*)<sym> = t847;

    // 0x180587efb: mov edi, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t770;

    // 0x180587f02: movzx edx, al
    *(bytes<0>*)<sym> = t848;
    *(bytes<0>*)<sym> = t849;

    // 0x180587f09: and edx, eax
    *(bytes<0>*)<sym> = t850;

    // 0x180587f0e: movzx eax, dil
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x180587f12: mov edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t767;

    // 0x180587f15: and edi, eax
    *(bytes<0>*)<sym> = t853;

    // 0x180587f2c: or eax, edx
    *(bytes<0>*)<sym> = t854;

    // 0x180587f2e: or eax, esi
    *(bytes<0>*)<sym> = t855;

    // 0x180587f30: or eax, edi
    *(bytes<0>*)<sym> = t856;

    // 0x180587f79: mov edx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t698;

    // 0x180588002: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10393;

    // 0x18058800a: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v10401;

    // 0x1805880db: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t857;
    *(uint8_t*)0x7fff001fefde = t858;
    *(uint8_t*)0x7fff001fefdd = t859;
    *(uint8_t*)0x7fff001fefdc = t860;
    *(uint8_t*)0x7fff001fefdb = t861;
    *(uint8_t*)0x7fff001fefda = t862;
    *(uint8_t*)0x7fff001fefd9 = t863;
    *(uint64_t*)0x7fff001fefd8 = v10615;

    // 0x1805880f7: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t864;
    *(uint8_t*)0x7fff001fefe6 = t865;
    *(uint8_t*)0x7fff001fefe5 = t866;
    *(uint8_t*)0x7fff001fefe4 = t867;
    *(uint8_t*)0x7fff001fefe3 = t868;
    *(uint8_t*)0x7fff001fefe2 = t869;
    *(uint8_t*)0x7fff001fefe1 = t870;
    *(uint64_t*)0x7fff001fefe0 = v10644;
```
