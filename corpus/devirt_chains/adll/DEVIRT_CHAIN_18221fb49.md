# Devirtualized pseudocode — chain adll_18221fb49

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221fb49` |
| seed | `0x404c43cbb554b27b` |
| insns_emulated | `1327` |
| expected_insns | `1266` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18221f154` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1149 |
| raw mem_writes | 1619 |
| stmts after lifting | 2768 |
| constant-only writes before fold | 1262 |
| constant-only writes after fold  | 1262 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 897 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2902 ^ v2900)
    t2 = (v2904 * v2900)
    t3 = (v2915 >> 0x3c)
    t4 = (v2924 >> 0x20)
    t5 = (v2926 >> (zext<64>(extract<7:0>(v2917)) & 0x3f))
    t6 = (v2933 ^ v2911)
    t7 = (v2949 ^ v2947)
    t8 = (v2951 * v2947)
    t9 = (v2962 >> 0x3c)
   t10 = (v2971 >> 0x20)
   t11 = (v2973 >> (zext<64>(extract<7:0>(v2964)) & 0x3f))
   t12 = (v2940 * v2900)
   t13 = (v2980 ^ v2958)
   t14 = (v2991 * v2947)
   t15 = (v2987 ^ v2998)
   t16 = (v3011 ^ v3009)
   t17 = (v3015 * v3009)
   t18 = (v3026 >> 0x3c)
   t19 = (v3035 >> 0x20)
   t20 = (v3037 >> (zext<64>(extract<7:0>(v3028)) & 0x3f))
   t21 = (v3051 + v3002)
   t22 = (v3044 ^ v3022)
   t23 = (v3061 * v3009)
   t24 = (v3068 ^ v2998)
   t25 = (v3079 ^ v3072)
   t26 = (v3090 ^ v3088)
   t27 = (v3103 * v3088)
   t28 = (v3114 >> 0x3c)
   t29 = (v3123 >> 0x20)
   t30 = (v3125 >> (zext<64>(extract<7:0>(v3116)) & 0x3f))
   t31 = (v3132 ^ v3110)
   t32 = (v3139 * v3088)
   t33 = (v3146 ^ v2998)
   t34 = (v3157 ^ v3150)
   t35 = (v3159 | v3081)
   t36 = concat(0x0, ((v3193 == 1) ? 0x1 : 0x0))
   t37 = (v3199 ^ v3197)
   t38 = (v3201 * v3197)
   t39 = (v3212 >> 0x3c)
   t40 = (v3221 >> 0x20)
   t41 = (v3223 >> (zext<64>(extract<7:0>(v3214)) & 0x3f))
   t42 = (v3230 ^ v3208)
   t43 = (v3237 * v3197)
   t44 = (v3244 ^ v2998)
   t45 = concat(0x0, ((v3263 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3271)
   t47 = (v3272 * v3053)
   t48 = (v3294 + v3279)
   t49 = (v3359 >> 0x24)
   t50 = zext<?>(v3370)
   t51 = zext<?>(v3373)
   t52 = (v3265 - 0x1)
   t53 = (v3381 & v3401)
   t54 = concat(0x0, ((v3423 == 0) ? 0x1 : 0x0))
   t55 = zext<?>(v3427)
   t56 = (v3401 & v3388)
   t57 = zext<?>(v3451)
   t58 = zext<?>(v3460)
   t59 = (v3461 << 0x24)
   t60 = (v3469 | v3436)
   t61 = (v3722 - v3724)
   t62 = (v3964 - v3724)
   t63 = (v3981 - v3734)
   t64 = (v3991 + v3983)
   t65 = (v3971 + v3734)
   t66 = (v4253 - v4245)
   t67 = (v4457 - v4245)
   t68 = (v4480 + v4472)
   t69 = (v4494 ^ v4490)
   t70 = (v4496 * v4490)
   t71 = (v4507 >> 0x3c)
   t72 = (v4516 >> 0x20)
   t73 = (v4518 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
   t74 = (v4557 - v4549)
   t75 = (v4525 ^ v4503)
   t76 = (v4567 * v4490)
   t77 = (v4580 ^ v4578)
   t78 = (v4582 * v4578)
   t79 = (v4593 >> 0x3c)
   t80 = (v4602 >> 0x20)
   t81 = (v4604 >> (zext<64>(extract<7:0>(v4595)) & 0x3f))
   t82 = (v4611 ^ v4589)
   t83 = (v4618 * v4578)
   t84 = (v4625 ^ v4574)
   t85 = (v4636 ^ v4629)
   t86 = (v4647 ^ v4645)
   t87 = (v4649 * v4645)
   t88 = (v4660 >> 0x3c)
   t89 = (v4669 >> 0x20)
   t90 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
   t91 = (v4678 ^ v4656)
   t92 = (v4685 * v4645)
   t93 = (v4692 ^ v4574)
   t94 = (v4703 ^ v4696)
   t95 = (v4705 | v4638)
   t96 = concat(extract<63:8>(v3971), ((v4745 == 1) ? 0x1 : 0x0))
   t97 = concat(extract<63:8>(v3971), 0x0)
   t98 = (v4758 ^ v4756)
   t99 = (v4760 * v4756)
  t100 = (v4771 >> 0x3c)
  t101 = (v4780 >> 0x20)
  t102 = (v4782 >> (zext<64>(extract<7:0>(v4773)) & 0x3f))
  t103 = (v4789 ^ v4767)
  t104 = (v4796 * v4756)
  t105 = (v4803 ^ v4574)
  t106 = concat(0x0, ((v4829 == 1) ? 0x1 : 0x0))
  t107 = (v4492 ^ v4833)
  t108 = (v4835 * v4833)
  t109 = (v4846 >> 0x3c)
  t110 = (v4855 >> 0x20)
  t111 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
  t112 = (v4864 ^ v4842)
  t113 = (v4880 * v4833)
  t114 = (v4887 ^ v4574)
  t115 = (v4891 - v4245)
  t116 = (v4930 + v4922)
  t117 = (v3734 + v4940)
  t118 = (v4974 + v4966)
  t119 = (v5036 - v5038)
  t120 = (v5048 + v5038)
  t121 = -(v5038)
  t122 = (v5070 + v5038)
  t123 = (v5038 - v5011)
  t124 = (v5090 + v5082)
  t125 = (v5102 + v5110)
  t126 = (v5155 - v5148)
  t127 = (v5165 + v5157)
  t128 = (v5177 + v5185)
  t129 = (v5034 >> 0x32)
  t130 = (v5261 - v5243)
  t131 = (v5271 + v5243)
  t132 = (v5325 - v3279)
  t133 = (v3973 - v5337)
  t134 = (v5349 + v5341)
  t135 = (v5405 + v5407)
  t136 = (v5409 + v5337)
  t137 = (v5427 + v5425)
  t138 = (v5546 + v4988)
  t139 = zext<?>(v5630)
  t140 = zext<?>(v5691)
  t141 = zext<?>(v5782)
  t142 = zext<?>(v5843)
  t143 = zext<?>(v5964)
  t144 = zext<?>(v6175)
  t145 = zext<?>(v6206)
  t146 = zext<?>(v6267)
  t147 = zext<?>(v6298)
  t148 = zext<?>(v6359)
  t149 = (v6412 + v6410)
  t150 = (v6433 + v6410)
  t151 = (v6414 + 0x17fffbd3d)
  t152 = (v6462 + v6454)
  t153 = concat(0x0, (((~(v6527) & ~(v6531)) == 1) ? 0x1 : 0x0))
  t154 = (v6537 ^ v6500)
  t155 = (v6539 + v6548)
  t156 = (v6564 + v6556)
  t157 = (v6574 ^ v6500)
  t158 = (v6583 + v6576)
  t159 = (v6606 ^ v6604)
  t160 = (v6608 * v6604)
  t161 = (v6619 >> 0x3c)
  t162 = (v6628 >> 0x20)
  t163 = (v6630 >> (zext<64>(extract<7:0>(v6621)) & 0x3f))
  t164 = (v6637 ^ v6615)
  t165 = (v6653 ^ v6651)
  t166 = (v6655 * v6651)
  t167 = (v6666 >> 0x3c)
  t168 = (v6675 >> 0x20)
  t169 = (v6677 >> (zext<64>(extract<7:0>(v6668)) & 0x3f))
  t170 = (v6644 * v6604)
  t171 = (v6684 ^ v6662)
  t172 = (v6695 * v6651)
  t173 = (v6691 ^ v6702)
  t174 = (v6715 ^ v6713)
  t175 = (v6719 * v6713)
  t176 = (v6730 >> 0x3c)
  t177 = (v6739 >> 0x20)
  t178 = (v6741 >> (zext<64>(extract<7:0>(v6732)) & 0x3f))
  t179 = (v6755 + v6706)
  t180 = (v6748 ^ v6726)
  t181 = (v6765 * v6713)
  t182 = (v6772 ^ v6702)
  t183 = (v6783 ^ v6776)
  t184 = (v6794 ^ v6792)
  t185 = (v6807 * v6792)
  t186 = (v6818 >> 0x3c)
  t187 = (v6827 >> 0x20)
  t188 = (v6829 >> (zext<64>(extract<7:0>(v6820)) & 0x3f))
  t189 = (v6836 ^ v6814)
  t190 = (v6843 * v6792)
  t191 = (v6850 ^ v6702)
  t192 = (v6861 ^ v6854)
  t193 = (v6566 * v6535)
  t194 = (v6863 | v6785)
  t195 = concat(0x0, ((v6897 == 1) ? 0x1 : 0x0))
  t196 = (v6903 ^ v6901)
  t197 = (v6905 * v6901)
  t198 = (v6916 >> 0x3c)
  t199 = (v6925 >> 0x20)
  t200 = (v6927 >> (zext<64>(extract<7:0>(v6918)) & 0x3f))
  t201 = (v6934 ^ v6912)
  t202 = (v6941 * v6901)
  t203 = (v6948 ^ v6702)
  t204 = concat(0x0, ((v6967 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6975)
  t206 = (v6976 * v6757)
  t207 = (v6998 + v6983)
  t208 = (v7019 ^ v6500)
  t209 = (v7021 + v6548)
  t210 = (v7036 + v7028)
  t211 = (v7038 * v6535)
  t212 = (v7063 >> 0x24)
  t213 = zext<?>(v7074)
  t214 = zext<?>(v7077)
  t215 = (v6969 - 0x1)
  t216 = (v7085 & v7105)
  t217 = concat(0x0, ((v7127 == 0) ? 0x1 : 0x0))
  t218 = zext<?>(v7131)
  t219 = (v7105 & v7092)
  t220 = zext<?>(v7155)
  t221 = zext<?>(v7164)
  t222 = (v7165 << 0x24)
  t223 = (v7173 | v7140)
  t224 = concat(0x0, (((~(v7198) & ~(v7202)) == 1) ? 0x1 : 0x0))
  t225 = (v7223 ^ v7221)
  t226 = (v7225 * v7221)
  t227 = (v7236 >> 0x3c)
  t228 = (v7245 >> 0x20)
  t229 = (v7247 >> (zext<64>(extract<7:0>(v7238)) & 0x3f))
  t230 = (v7263 ^ v7261)
  t231 = (v7265 * v7261)
  t232 = (v7276 >> 0x3c)
  t233 = (v7285 >> 0x20)
  t234 = (v7287 >> (zext<64>(extract<7:0>(v7278)) & 0x3f))
  t235 = (v7254 ^ v7232)
  t236 = (v7301 * v7221)
  t237 = (v7294 ^ v7272)
  t238 = (v7312 * v7261)
  t239 = (v7308 ^ v7319)
  t240 = (v7330 ^ v7323)
  t241 = (v7341 ^ v7339)
  t242 = (v7343 * v7339)
  t243 = (v7354 >> 0x3c)
  t244 = (v7363 >> 0x20)
  t245 = (v7365 >> (zext<64>(extract<7:0>(v7356)) & 0x3f))
  t246 = (v7372 ^ v7350)
  t247 = (v7379 * v7339)
  t248 = (v7386 ^ v7319)
  t249 = (v7397 ^ v7390)
  t250 = zext<?>(v7406)
  t251 = zext<?>(v7409)
  t252 = (v7428 - v7430)
  t253 = (v7432 * v7410)
  t254 = (v7399 | v7332)
  t255 = concat(extract<63:8>(v7390), ((v7449 == 1) ? 0x1 : 0x0))
  t256 = (v7455 ^ v7453)
  t257 = (v7457 * v7453)
  t258 = (v7468 >> 0x3c)
  t259 = (v7477 >> 0x20)
  t260 = (v7479 >> (zext<64>(extract<7:0>(v7470)) & 0x3f))
  t261 = (v7486 ^ v7464)
  t262 = (v7558 * v7453)
  t263 = concat(0x0, ((((~(v7198) & ~(v7202)) == 1) ? 0x1 : 0x0) & ((v7449 == 1) ? 0x1 : 0x0)))
  t264 = (v7565 ^ v7319)
  t265 = concat(0x0, ((v7591 == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v7598)
  t267 = zext<?>(v7601)
  t268 = (v7624 ^ v7622)
  t269 = (v7626 * v7622)
  t270 = (v7637 >> 0x3c)
  t271 = (v7646 >> 0x20)
  t272 = (v7648 >> (zext<64>(extract<7:0>(v7639)) & 0x3f))
  t273 = (v7655 ^ v7633)
  t274 = (v7662 * v7622)
  t275 = (v7669 ^ v7319)
  t276 = (v7673 - v7430)
  t277 = (v7690 - v7440)
  t278 = (v7700 + v7692)
  t279 = (v7702 * v7609)
  t280 = concat(extract<63:8>(v7710), (((~(v7733) & ~(v7737)) == 1) ? 0x1 : 0x0))
  t281 = (v7743 ^ v7741)
  t282 = (v7745 * v7741)
  t283 = (v7756 >> 0x3c)
  t284 = (v7765 >> 0x20)
  t285 = (v7767 >> (zext<64>(extract<7:0>(v7758)) & 0x3f))
  t286 = (v7774 ^ v7752)
  t287 = (v7796 * v7741)
  t288 = (v7811 ^ v7807)
  t289 = (v7813 * v7807)
  t290 = (v7824 >> 0x3c)
  t291 = (v7833 >> 0x20)
  t292 = (v7835 >> (zext<64>(extract<7:0>(v7826)) & 0x3f))
  t293 = (v7842 ^ v7820)
  t294 = (v7849 * v7807)
  t295 = (v7803 ^ v7856)
  t296 = (v7867 ^ v7860)
  t297 = (v7878 ^ v7876)
  t298 = (v7880 * v7876)
  t299 = (v7891 >> 0x3c)
  t300 = (v7900 >> 0x20)
  t301 = (v7902 >> (zext<64>(extract<7:0>(v7893)) & 0x3f))
  t302 = (v7909 ^ v7887)
  t303 = (v7916 * v7876)
  t304 = (v7923 ^ v7856)
  t305 = (v7934 ^ v7927)
  t306 = zext<?>(v7943)
  t307 = concat(extract<63:8>(v7944), (extract<7:0>(v7729) & (((~(v7733) & ~(v7737)) == 1) ? 0x1 : 0x0)))
  t308 = (v7680 + v7440)
  t309 = (v7953 + v7714)
  t310 = (v7963 - v7955)
  t311 = zext<?>(v7974)
  t312 = (v7965 * v7975)
  t313 = (v7936 | v7869)
  t314 = concat(extract<63:8>(v7869), ((v7997 == 1) ? 0x1 : 0x0))
  t315 = (v8003 ^ v8001)
  t316 = (v8016 * v8001)
  t317 = (v8027 >> 0x3c)
  t318 = (v8036 >> 0x20)
  t319 = (v8038 >> (zext<64>(extract<7:0>(v8029)) & 0x3f))
  t320 = (v8045 ^ v8023)
  t321 = (v8052 * v8001)
  t322 = concat(extract<63:8>(v7869), (((v7997 == 1) ? 0x1 : 0x0) & (((~(v7733) & ~(v7737)) == 1) ? 0x1 : 0x0)))
  t323 = (v8059 ^ v7856)
  t324 = concat(0x0, ((v8092 == 1) ? 0x1 : 0x0))
  t325 = (v8100 ^ v8098)
  t326 = (v8102 * v8098)
  t327 = (v8113 >> 0x3c)
  t328 = (v8122 >> 0x20)
  t329 = (v8124 >> (zext<64>(extract<7:0>(v8115)) & 0x3f))
  t330 = zext<?>(v8139)
  t331 = zext<?>(v8142)
  t332 = (v8131 ^ v8109)
  t333 = (v8161 * v8098)
  t334 = (v8168 ^ v7856)
  t335 = (v8172 - v7955)
  t336 = (v8179 - v7988)
  t337 = (v8195 + v8187)
  t338 = (v8209 ^ v8205)
  t339 = (v8211 * v8205)
  t340 = (v8222 >> 0x3c)
  t341 = (v8231 >> 0x20)
  t342 = (v8233 >> (zext<64>(extract<7:0>(v8224)) & 0x3f))
  t343 = (v8197 * v8143)
  t344 = (v7988 + v8247)
  t345 = (v8251 + v7955)
  t346 = (v8272 - v8264)
  t347 = (v8240 ^ v8218)
  t348 = (v8282 * v8205)
  t349 = (v8295 ^ v8293)
  t350 = (v8297 * v8293)
  t351 = (v8308 >> 0x3c)
  t352 = (v8317 >> 0x20)
  t353 = (v8319 >> (zext<64>(extract<7:0>(v8310)) & 0x3f))
  t354 = (v8326 ^ v8304)
  t355 = (v8333 * v8293)
  t356 = (v8340 ^ v8289)
  t357 = (v8351 ^ v8344)
  t358 = (v8362 ^ v8360)
  t359 = (v8364 * v8360)
  t360 = (v8375 >> 0x3c)
  t361 = (v8384 >> 0x20)
  t362 = (v8386 >> (zext<64>(extract<7:0>(v8377)) & 0x3f))
  t363 = (v8393 ^ v8371)
  t364 = (v8400 * v8360)
  t365 = (v8407 ^ v8289)
  t366 = (v8418 ^ v8411)
  t367 = zext<?>(v8429)
  t368 = concat(extract<63:8>(v8430), ((((~(v6527) & ~(v6531)) == 1) ? 0x1 : 0x0) & v7212))
  t369 = zext<?>(v8440)
  t370 = (v8274 * v8441)
  t371 = (v8420 | v8353)
  t372 = concat(extract<63:8>(v7680), ((v8463 == 1) ? 0x1 : 0x0))
  t373 = concat(extract<63:8>(v7680), (((v8463 == 1) ? 0x1 : 0x0) & (((~(v6527) & ~(v6531)) == 1) ? 0x1 : 0x0)))
  t374 = (v8476 ^ v8474)
  t375 = (v8478 * v8474)
  t376 = (v8489 >> 0x3c)
  t377 = (v8498 >> 0x20)
  t378 = (v8500 >> (zext<64>(extract<7:0>(v8491)) & 0x3f))
  t379 = (v8507 ^ v8485)
  t380 = (v8514 * v8474)
  t381 = (v8521 ^ v8289)
  t382 = concat(0x0, ((v8547 == 1) ? 0x1 : 0x0))
  t383 = (v8207 ^ v8551)
  t384 = (v8553 * v8551)
  t385 = (v8564 >> 0x3c)
  t386 = (v8573 >> 0x20)
  t387 = (v8575 >> (zext<64>(extract<7:0>(v8566)) & 0x3f))
  t388 = zext<?>(v8590)
  t389 = zext<?>(v8593)
  t390 = (v8582 ^ v8560)
  t391 = (v8601 * v8551)
  t392 = (v8608 ^ v8289)
  t393 = (v8612 - v7955)
  t394 = (v8619 - v7988)
  t395 = (v8627 - v8247)
  t396 = (v8635 - v8454)
  t397 = (v8651 + v8643)
  t398 = (v7440 + v8661)
  t399 = (v8663 + v7710)
  t400 = (v8671 + v8251)
  t401 = (v8679 + v8454)
  t402 = (v8695 + v8687)
  t403 = (v8653 * v8594)
  t404 = (v8697 + v8705)
  t405 = zext<?>(v8719)
  t406 = concat(extract<63:8>(v8720), ~(extract<7:0>(v8717)))
  t407 = concat(extract<63:8>(v8720), (~(extract<7:0>(v8717)) | ((v6506 == 1) ? 0x1 : 0x0)))
  t408 = (v8731 ^ v8717)
  t409 = zext<?>(v8741)
  t410 = zext<?>(v8744)
  t411 = (v8745 | v8594)
  t412 = (v8761 - v8763)
  t413 = (v8765 * v8752)
  t414 = (v8773 + v8763)
  t415 = (v8785 - v8763)
  t416 = (v8787 * v8752)
  t417 = (v8795 + v8763)
  t418 = (v8763 - v8733)
  t419 = (v8815 + v8807)
  t420 = (v8825 + v8733)
  t421 = (v8817 * v8752)
  t422 = (v8827 + v8835)
  t423 = (v8871 ^ v8717)
  t424 = (v8880 - v8873)
  t425 = (v8890 + v8882)
  t426 = (v8900 + v8873)
  t427 = (v8892 * v8752)
  t428 = (v8902 + v8910)
  t429 = (v8933 ^ v8717)
  t430 = (v8944 ^ v8717)
  t431 = concat(extract<63:8>(v8935), (extract<7:0>(v8935) ^ 0x79))
  t432 = concat(extract<63:8>(v8935), ((extract<7:0>(v8935) ^ 0x79) + 0x74))
  t433 = (v8759 >> (zext<64>(((extract<7:0>(v8935) ^ 0x79) + 0x74)) & 0x3f))
  t434 = (v8986 - v8968)
  t435 = (v8988 * v8752)
  t436 = (v8996 + v8968)
  t437 = (v8946 - v8937)
  t438 = (v9040 + v9032)
  t439 = (v9050 - v6983)
  t440 = (v9052 * v9060)
  t441 = (v7682 - v9062)
  t442 = (v9074 + v9066)
  t443 = (v9076 * v9084)
  t444 = (v9084 | v9060)
  t445 = (v9097 + v8937)
  t446 = (v9042 * v9090)
  t447 = (v9099 + v9107)
  t448 = (v9130 + v9132)
  t449 = (v9134 + v9062)
  t450 = (v9152 + v9150)
  t451 = (v9154 + v9086)
  t452 = (v9181 | v7975)
  t453 = (v9190 * v9090)
  t454 = (v9090 * v9196)
  t455 = (v9202 + v9198)
  t456 = (v9204 * v9183)
  t457 = (v8594 | v8441)
  t458 = (v9198 - v9212)
  t459 = (v9231 + v9223)
  t460 = (v9233 * v9216)
  t461 = (v9192 + v9132)
  t462 = (v9245 + v9212)
  t463 = (v9253 + v9241)
  t464 = (v9269 + v9261)
  t465 = (v9271 + v8709)
  t466 = extract<63:56>(v2056)
  t467 = extract<55:48>(v2056)
  t468 = extract<47:40>(v2056)
  t469 = extract<39:32>(v2056)
  t470 = extract<31:24>(v2056)
  t471 = extract<23:16>(v2056)
  t472 = extract<15:8>(v2056)
  t473 = extract<63:56>(v2055)
  t474 = extract<55:48>(v2055)
  t475 = extract<47:40>(v2055)
  t476 = extract<39:32>(v2055)
  t477 = extract<31:24>(v2055)
  t478 = extract<23:16>(v2055)
  t479 = extract<15:8>(v2055)
  t480 = extract<63:56>(v2049)
  t481 = extract<55:48>(v2049)
  t482 = extract<47:40>(v2049)
  t483 = extract<39:32>(v2049)
  t484 = extract<31:24>(v2049)
  t485 = extract<23:16>(v2049)
  t486 = extract<15:8>(v2049)
  t487 = extract<63:56>(v2053)
  t488 = extract<55:48>(v2053)
  t489 = extract<47:40>(v2053)
  t490 = extract<39:32>(v2053)
  t491 = extract<31:24>(v2053)
  t492 = extract<23:16>(v2053)
  t493 = extract<15:8>(v2053)
  t494 = extract<63:56>(v2054)
  t495 = extract<55:48>(v2054)
  t496 = extract<47:40>(v2054)
  t497 = extract<39:32>(v2054)
  t498 = extract<31:24>(v2054)
  t499 = extract<23:16>(v2054)
  t500 = extract<15:8>(v2054)
  t501 = extract<63:56>(v2050)
  t502 = extract<55:48>(v2050)
  t503 = extract<47:40>(v2050)
  t504 = extract<39:32>(v2050)
  t505 = extract<31:24>(v2050)
  t506 = extract<23:16>(v2050)
  t507 = extract<15:8>(v2050)
  t508 = extract<63:56>(v2059)
  t509 = extract<55:48>(v2059)
  t510 = extract<47:40>(v2059)
  t511 = extract<39:32>(v2059)
  t512 = extract<31:24>(v2059)
  t513 = extract<23:16>(v2059)
  t514 = extract<15:8>(v2059)
  t515 = extract<63:56>(v2058)
  t516 = extract<55:48>(v2058)
  t517 = extract<47:40>(v2058)
  t518 = extract<39:32>(v2058)
  t519 = extract<31:24>(v2058)
  t520 = extract<23:16>(v2058)
  t521 = extract<15:8>(v2058)
  t522 = extract<63:56>(v2057)
  t523 = extract<55:48>(v2057)
  t524 = extract<47:40>(v2057)
  t525 = extract<39:32>(v2057)
  t526 = extract<31:24>(v2057)
  t527 = extract<23:16>(v2057)
  t528 = extract<15:8>(v2057)
  t529 = extract<63:56>(v2048)
  t530 = extract<55:48>(v2048)
  t531 = extract<47:40>(v2048)
  t532 = extract<39:32>(v2048)
  t533 = extract<31:24>(v2048)
  t534 = extract<23:16>(v2048)
  t535 = extract<15:8>(v2048)
  t536 = extract<63:56>(v2051)
  t537 = extract<55:48>(v2051)
  t538 = extract<47:40>(v2051)
  t539 = extract<39:32>(v2051)
  t540 = extract<31:24>(v2051)
  t541 = extract<23:16>(v2051)
  t542 = extract<15:8>(v2051)
  t543 = extract<63:56>(v3013)
  t544 = extract<55:48>(v3013)
  t545 = extract<47:40>(v3013)
  t546 = extract<39:32>(v3013)
  t547 = extract<31:24>(v3013)
  t548 = extract<23:16>(v3013)
  t549 = extract<15:8>(v3013)
  t550 = (v3248 - v3255)
  t551 = (extract<31:0>(v3269) & extract<31:0>(v3195))
  t552 = extract<63:56>(v3279)
  t553 = extract<55:48>(v3279)
  t554 = extract<47:40>(v3279)
  t555 = extract<39:32>(v3279)
  t556 = extract<31:24>(v3279)
  t557 = extract<23:16>(v3279)
  t558 = extract<15:8>(v3279)
  t559 = extract<63:56>(v3296)
  t560 = extract<55:48>(v3296)
  t561 = extract<47:40>(v3296)
  t562 = extract<39:32>(v3296)
  t563 = extract<31:24>(v3296)
  t564 = extract<23:16>(v3296)
  t565 = extract<15:8>(v3296)
  t566 = extract<31:0>(v3361)
  t567 = (v3370 | 0x3fffff)
  t568 = extract<63:56>(v3357)
  t569 = extract<55:48>(v3357)
  t570 = extract<47:40>(v3357)
  t571 = extract<39:32>(v3357)
  t572 = extract<31:24>(v3357)
  t573 = extract<23:16>(v3357)
  t574 = extract<15:8>(v3357)
  t575 = (v3403 - v3401)
  t576 = (extract<31:0>(v3425) + extract<31:0>(v3361))
  t577 = (v3403 - v3436)
  t578 = (v3427 - (v3373 + zext<?>(v3445)))
  t579 = (v3451 + 0x3fffff)
  t580 = extract<63:56>(v3798)
  t581 = extract<55:48>(v3798)
  t582 = extract<47:40>(v3798)
  t583 = extract<39:32>(v3798)
  t584 = extract<31:24>(v3798)
  t585 = extract<23:16>(v3798)
  t586 = extract<15:8>(v3798)
  t587 = extract<63:56>(v3811)
  t588 = extract<55:48>(v3811)
  t589 = extract<47:40>(v3811)
  t590 = extract<39:32>(v3811)
  t591 = extract<31:24>(v3811)
  t592 = extract<23:16>(v3811)
  t593 = extract<15:8>(v3811)
  t594 = extract<63:56>(v3476)
  t595 = extract<55:48>(v3476)
  t596 = extract<47:40>(v3476)
  t597 = extract<39:32>(v3476)
  t598 = extract<31:24>(v3476)
  t599 = extract<23:16>(v3476)
  t600 = extract<15:8>(v3476)
  t601 = (v4807 - v4814)
  t602 = extract<63:56>(v4988)
  t603 = extract<55:48>(v4988)
  t604 = extract<47:40>(v4988)
  t605 = extract<39:32>(v4988)
  t606 = extract<31:24>(v4988)
  t607 = extract<23:16>(v4988)
  t608 = extract<15:8>(v4988)
  t609 = extract<63:56>(v5114)
  t610 = extract<55:48>(v5114)
  t611 = extract<47:40>(v5114)
  t612 = extract<39:32>(v5114)
  t613 = extract<31:24>(v5114)
  t614 = extract<23:16>(v5114)
  t615 = extract<15:8>(v5114)
  t616 = extract<63:56>(v5189)
  t617 = extract<55:48>(v5189)
  t618 = extract<47:40>(v5189)
  t619 = extract<39:32>(v5189)
  t620 = extract<31:24>(v5189)
  t621 = extract<23:16>(v5189)
  t622 = extract<15:8>(v5189)
  t623 = extract<63:56>(v5052)
  t624 = extract<55:48>(v5052)
  t625 = extract<47:40>(v5052)
  t626 = extract<39:32>(v5052)
  t627 = extract<31:24>(v5052)
  t628 = extract<23:16>(v5052)
  t629 = extract<15:8>(v5052)
  t630 = extract<63:56>(v5275)
  t631 = extract<55:48>(v5275)
  t632 = extract<47:40>(v5275)
  t633 = extract<39:32>(v5275)
  t634 = extract<31:24>(v5275)
  t635 = extract<23:16>(v5275)
  t636 = extract<15:8>(v5275)
  t637 = extract<63:56>(v5074)
  t638 = extract<55:48>(v5074)
  t639 = extract<47:40>(v5074)
  t640 = extract<39:32>(v5074)
  t641 = extract<31:24>(v5074)
  t642 = extract<23:16>(v5074)
  t643 = extract<15:8>(v5074)
  t644 = extract<63:56>(v5437)
  t645 = extract<55:48>(v5437)
  t646 = extract<47:40>(v5437)
  t647 = extract<39:32>(v5437)
  t648 = extract<31:24>(v5437)
  t649 = extract<23:16>(v5437)
  t650 = extract<15:8>(v5437)
  t651 = concat(v5295, v5296, v5297, v5298, v5299, v5300, v5301, v5302, v2588, v2589, v2590, v2591, v2592, v2593, v2594, v2595)
  t652 = concat(v5284, v5285, v5286, v5287, v5288, v5289, v5290, v5291, v5251, v5252, v5253, v5254, v5255, v5256, v5257, v5258)
  t653 = concat(v2462, v2463, v2464, v2465, v2466, v2467, v2468, v2469, v2443, v2444, v2445, v2446, v2447, v2448, v2449, v2450)
  t654 = concat(v2413, v2414, v2415, v2416, v2417, v2418, v2419, v2420, v2402, v2403, v2404, v2405, v2406, v2407, v2408, v2409)
  t655 = concat(v2334, v2335, v2336, v2337, v2338, v2339, v2340, v2341, v2315, v2316, v2317, v2318, v2319, v2320, v2321, v2322)
  t656 = concat(v5198, v5199, v5200, v5201, v5202, v5203, v5204, v5205, v2179, v2180, v2181, v2182, v2183, v2184, v2185, v2186)
  t657 = concat(v2187, v2188, v2189, v2190, v2191, v2192, v2193, v2194, v2168, v2169, v2170, v2171, v2172, v2173, v2174, v2175)
  t658 = concat(v2138, v2139, v2140, v2141, v2142, v2143, v2144, v2145, v5136, v5137, v5138, v5139, v5140, v5141, v5142, v5143)
  t659 = concat(v2116, v2117, v2118, v2119, v2120, v2121, v2122, v2123, v2097, v2098, v2099, v2100, v2101, v2102, v2103, v2104)
  t660 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v5125, v5126, v5127, v5128, v5129, v5130, v5131, v5132)
  t661 = extract<63:56>(v6414)
  t662 = extract<55:48>(v6414)
  t663 = extract<47:40>(v6414)
  t664 = extract<39:32>(v6414)
  t665 = extract<31:24>(v6414)
  t666 = extract<23:16>(v6414)
  t667 = extract<15:8>(v6414)
  t668 = extract<63:56>(v6435)
  t669 = extract<55:48>(v6435)
  t670 = extract<47:40>(v6435)
  t671 = extract<39:32>(v6435)
  t672 = extract<31:24>(v6435)
  t673 = extract<23:16>(v6435)
  t674 = extract<15:8>(v6435)
  t675 = extract<63:56>(v5570)
  t676 = extract<55:48>(v5570)
  t677 = extract<47:40>(v5570)
  t678 = extract<39:32>(v5570)
  t679 = extract<31:24>(v5570)
  t680 = extract<23:16>(v5570)
  t681 = extract<15:8>(v5570)
  t682 = (v6500 - v6502)
  t683 = ((v6506 == 1) ? 0x1 : 0x0)
  t684 = (v6500 - v6516)
  t685 = extract<63:56>(v6585)
  t686 = extract<55:48>(v6585)
  t687 = extract<47:40>(v6585)
  t688 = extract<39:32>(v6585)
  t689 = extract<31:24>(v6585)
  t690 = extract<23:16>(v6585)
  t691 = extract<15:8>(v6585)
  t692 = extract<63:56>(v6717)
  t693 = extract<55:48>(v6717)
  t694 = extract<47:40>(v6717)
  t695 = extract<39:32>(v6717)
  t696 = extract<31:24>(v6717)
  t697 = extract<23:16>(v6717)
  t698 = extract<15:8>(v6717)
  t699 = (v6952 - v6959)
  t700 = (extract<31:0>(v6973) & extract<31:0>(v6899))
  t701 = extract<63:56>(v6983)
  t702 = extract<55:48>(v6983)
  t703 = extract<47:40>(v6983)
  t704 = extract<39:32>(v6983)
  t705 = extract<31:24>(v6983)
  t706 = extract<23:16>(v6983)
  t707 = extract<15:8>(v6983)
  t708 = extract<63:56>(v7000)
  t709 = extract<55:48>(v7000)
  t710 = extract<47:40>(v7000)
  t711 = extract<39:32>(v7000)
  t712 = extract<31:24>(v7000)
  t713 = extract<23:16>(v7000)
  t714 = extract<15:8>(v7000)
  t715 = extract<63:56>(v7046)
  t716 = extract<55:48>(v7046)
  t717 = extract<47:40>(v7046)
  t718 = extract<39:32>(v7046)
  t719 = extract<31:24>(v7046)
  t720 = extract<23:16>(v7046)
  t721 = extract<15:8>(v7046)
  t722 = extract<31:0>(v7065)
  t723 = (v7074 | 0x3fffff)
  t724 = extract<63:56>(v7061)
  t725 = extract<55:48>(v7061)
  t726 = extract<47:40>(v7061)
  t727 = extract<39:32>(v7061)
  t728 = extract<31:24>(v7061)
  t729 = extract<23:16>(v7061)
  t730 = extract<15:8>(v7061)
  t731 = (v7107 - v7105)
  t732 = (extract<31:0>(v7129) + extract<31:0>(v7065))
  t733 = (v7107 - v7140)
  t734 = (v7131 - (v7077 + zext<?>(v7149)))
  t735 = (v7155 + 0x3fffff)
  t736 = (v6500 - v7187)
  t737 = extract<63:56>(v6500)
  t738 = extract<55:48>(v6500)
  t739 = extract<47:40>(v6500)
  t740 = extract<39:32>(v6500)
  t741 = extract<31:24>(v6500)
  t742 = extract<23:16>(v6500)
  t743 = extract<15:8>(v6500)
  t744 = extract<31:0>(v6500)
  t745 = (v7406 & extract<31:0>(v7215))
  t746 = extract<63:56>(v7410)
  t747 = extract<55:48>(v7410)
  t748 = extract<47:40>(v7410)
  t749 = extract<39:32>(v7410)
  t750 = extract<31:24>(v7409)
  t751 = extract<23:16>(v7409)
  t752 = extract<15:8>(v7409)
  t753 = extract<63:56>(v7504)
  t754 = extract<55:48>(v7504)
  t755 = extract<47:40>(v7504)
  t756 = extract<39:32>(v7504)
  t757 = extract<31:24>(v7504)
  t758 = extract<23:16>(v7504)
  t759 = extract<15:8>(v7504)
  t760 = extract<63:56>(v7517)
  t761 = extract<55:48>(v7517)
  t762 = extract<47:40>(v7517)
  t763 = extract<39:32>(v7517)
  t764 = extract<31:24>(v7517)
  t765 = extract<23:16>(v7517)
  t766 = extract<15:8>(v7517)
  t767 = extract<63:56>(v7545)
  t768 = extract<55:48>(v7545)
  t769 = extract<47:40>(v7545)
  t770 = extract<39:32>(v7545)
  t771 = extract<31:24>(v7545)
  t772 = extract<23:16>(v7545)
  t773 = extract<15:8>(v7545)
  t774 = (v7576 - v7583)
  t775 = ((((~(v7198) & ~(v7202)) == 1) ? 0x1 : 0x0) & ((v7449 == 1) ? 0x1 : 0x0))
  t776 = zext<?>(v7597)
  t777 = (extract<31:0>(v7595) & v7598)
  t778 = extract<63:56>(v7602)
  t779 = extract<55:48>(v7602)
  t780 = extract<47:40>(v7602)
  t781 = extract<39:32>(v7602)
  t782 = extract<31:24>(v7601)
  t783 = extract<23:16>(v7601)
  t784 = extract<15:8>(v7601)
  t785 = extract<63:56>(v7710)
  t786 = extract<55:48>(v7710)
  t787 = extract<47:40>(v7710)
  t788 = extract<39:32>(v7710)
  t789 = extract<31:24>(v7710)
  t790 = extract<23:16>(v7710)
  t791 = extract<15:8>(v7710)
  t792 = (v7729 - v7727)
  t793 = extract<63:56>(v7180)
  t794 = extract<55:48>(v7180)
  t795 = extract<47:40>(v7180)
  t796 = extract<39:32>(v7180)
  t797 = extract<31:24>(v7180)
  t798 = extract<23:16>(v7180)
  t799 = extract<15:8>(v7180)
  t800 = extract<31:0>(v7729)
  t801 = (extract<7:0>(v7729) & (((~(v7733) & ~(v7737)) == 1) ? 0x1 : 0x0))
  t802 = zext<?>(v7973)
  t803 = extract<63:56>(v7975)
  t804 = extract<55:48>(v7975)
  t805 = extract<47:40>(v7975)
  t806 = extract<39:32>(v7975)
  t807 = extract<31:24>(v7974)
  t808 = extract<23:16>(v7974)
  t809 = extract<15:8>(v7974)
  t810 = extract<63:56>(v7809)
  t811 = extract<55:48>(v7809)
  t812 = extract<47:40>(v7809)
  t813 = extract<39:32>(v7809)
  t814 = extract<31:24>(v7809)
  t815 = extract<23:16>(v7809)
  t816 = extract<15:8>(v7809)
  t817 = (v8070 - v8077)
  t818 = (((v7997 == 1) ? 0x1 : 0x0) & (((~(v7733) & ~(v7737)) == 1) ? 0x1 : 0x0))
  t819 = zext<?>(v8138)
  t820 = (extract<31:0>(v8096) & v8139)
  t821 = extract<63:56>(v8143)
  t822 = extract<55:48>(v8143)
  t823 = extract<47:40>(v8143)
  t824 = extract<39:32>(v8143)
  t825 = extract<31:24>(v8142)
  t826 = extract<23:16>(v8142)
  t827 = extract<15:8>(v8142)
  t828 = extract<63:56>(v8251)
  t829 = extract<55:48>(v8251)
  t830 = extract<47:40>(v8251)
  t831 = extract<39:32>(v8251)
  t832 = extract<31:24>(v8251)
  t833 = extract<23:16>(v8251)
  t834 = extract<15:8>(v8251)
  t835 = extract<31:0>(v8427)
  t836 = ((((~(v6527) & ~(v6531)) == 1) ? 0x1 : 0x0) & v7212)
  t837 = zext<?>(v8439)
  t838 = extract<63:56>(v8441)
  t839 = extract<55:48>(v8441)
  t840 = extract<47:40>(v8441)
  t841 = extract<39:32>(v8441)
  t842 = extract<31:24>(v8440)
  t843 = extract<23:16>(v8440)
  t844 = extract<15:8>(v8440)
  t845 = (v8525 - v8532)
  t846 = (((v8463 == 1) ? 0x1 : 0x0) & (((~(v6527) & ~(v6531)) == 1) ? 0x1 : 0x0))
  t847 = zext<?>(v8589)
  t848 = (extract<31:0>(v8549) & v8590)
  t849 = extract<31:0>(v8717)
  t850 = (~(extract<7:0>(v8717)) | ((v6506 == 1) ? 0x1 : 0x0))
  t851 = zext<?>(v8740)
  t852 = (v8741 & 0x1)
  t853 = extract<63:56>(v8709)
  t854 = extract<55:48>(v8709)
  t855 = extract<47:40>(v8709)
  t856 = extract<39:32>(v8709)
  t857 = extract<31:24>(v8709)
  t858 = extract<23:16>(v8709)
  t859 = extract<15:8>(v8709)
  t860 = extract<63:56>(v8839)
  t861 = extract<55:48>(v8839)
  t862 = extract<47:40>(v8839)
  t863 = extract<39:32>(v8839)
  t864 = extract<31:24>(v8839)
  t865 = extract<23:16>(v8839)
  t866 = extract<15:8>(v8839)
  t867 = extract<63:56>(v8914)
  t868 = extract<55:48>(v8914)
  t869 = extract<47:40>(v8914)
  t870 = extract<39:32>(v8914)
  t871 = extract<31:24>(v8914)
  t872 = extract<23:16>(v8914)
  t873 = extract<15:8>(v8914)
  t874 = extract<63:56>(v8777)
  t875 = extract<55:48>(v8777)
  t876 = extract<47:40>(v8777)
  t877 = extract<39:32>(v8777)
  t878 = extract<31:24>(v8777)
  t879 = extract<23:16>(v8777)
  t880 = extract<15:8>(v8777)
  t881 = extract<63:56>(v9000)
  t882 = extract<55:48>(v9000)
  t883 = extract<47:40>(v9000)
  t884 = extract<39:32>(v9000)
  t885 = extract<31:24>(v9000)
  t886 = extract<23:16>(v9000)
  t887 = extract<15:8>(v9000)
  t888 = extract<63:56>(v8799)
  t889 = extract<55:48>(v8799)
  t890 = extract<47:40>(v8799)
  t891 = extract<39:32>(v8799)
  t892 = extract<31:24>(v8799)
  t893 = extract<23:16>(v8799)
  t894 = extract<15:8>(v8799)
  t895 = extract<63:56>(v9111)
  t896 = extract<55:48>(v9111)
  t897 = extract<47:40>(v9111)
  t898 = extract<39:32>(v9111)
  t899 = extract<31:24>(v9111)
  t900 = extract<23:16>(v9111)
  t901 = extract<15:8>(v9111)
  t902 = extract<63:56>(v9162)
  t903 = extract<55:48>(v9162)
  t904 = extract<47:40>(v9162)
  t905 = extract<39:32>(v9162)
  t906 = extract<31:24>(v9162)
  t907 = extract<23:16>(v9162)
  t908 = extract<15:8>(v9162)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1800c7f39: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18224be3f: mov rbp, rsp
    rbp = v2770;

    // 0x18224be49: mov rbx, qword ptr [r12 + 0x68]
    rbx = v2050;

    // 0x18224be4e: mov rax, qword ptr [r12 + 0x148]
    rax = v2484;

    // 0x18224be56: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18224be82: mov r15, rsi
    r15 = v2829;

    // 0x18224bed1: mov rdi, rbx
    rdi = v2792;

    // 0x18224bed4: xor rdi, r8
    rdi = t1;

    // 0x18224bed7: imul rdi, r8
    rdi = t2;

    // 0x18224bedb: mov rcx, rdi
    rcx = v2911;

    // 0x18224bede: shr rcx, 0x3c
    rcx = t3;

    // 0x18224bee2: mov r9, rdi
    r9 = v2911;

    // 0x18224bee5: shr r9, 0x20
    r9 = t4;

    // 0x18224bee9: shr r9, cl
    r9 = t5;

    // 0x18224beec: xor r9, rdi
    r9 = t6;

    // 0x18224bef9: mov r11, rbx
    r11 = v2792;

    // 0x18224befc: xor r11, r10
    r11 = t7;

    // 0x18224beff: imul r11, r10
    r11 = t8;

    // 0x18224bf03: mov rcx, r11
    rcx = v2958;

    // 0x18224bf06: shr rcx, 0x3c
    rcx = t9;

    // 0x18224bf0a: mov rdi, r11
    rdi = v2958;

    // 0x18224bf0d: shr rdi, 0x20
    rdi = t10;

    // 0x18224bf11: shr rdi, cl
    rdi = t11;

    // 0x18224bf14: imul r9, r8
    r9 = t12;

    // 0x18224bf18: xor rdi, r11
    rdi = t13;

    // 0x18224bf1b: imul rdi, r10
    rdi = t14;

    // 0x18224bf1f: xor r9, rdi
    r9 = t15;

    // 0x18224bf2c: mov r11, rbx
    r11 = v2792;

    // 0x18224bf2f: mov r13, rbx
    r13 = v2792;

    // 0x18224bf32: xor r11, r10
    r11 = t16;

    // 0x18224bf35: imul r11, r10
    r11 = t17;

    // 0x18224bf39: mov rcx, r11
    rcx = v3022;

    // 0x18224bf3c: shr rcx, 0x3c
    rcx = t18;

    // 0x18224bf40: mov rbx, r11
    rbx = v3022;

    // 0x18224bf43: shr rbx, 0x20
    rbx = t19;

    // 0x18224bf47: shr rbx, cl
    rbx = t20;

    // 0x18224bf54: add r8, r9
    r8 = t21;

    // 0x18224bf57: xor rbx, r11
    rbx = t22;

    // 0x18224bf5a: imul rbx, r10
    rbx = t23;

    // 0x18224bf5e: xor rbx, rdi
    rbx = t24;

    // 0x18224bf6b: xor r9, rbx
    r9 = t25;

    // 0x18224bf78: mov r11, r13
    r11 = v3013;

    // 0x18224bf7f: xor r11, r10
    r11 = t26;

    // 0x18224bf82: imul r11, r10
    r11 = t27;

    // 0x18224bf86: mov rcx, r11
    rcx = v3110;

    // 0x18224bf89: shr rcx, 0x3c
    rcx = t28;

    // 0x18224bf8d: mov rbx, r11
    rbx = v3110;

    // 0x18224bf90: shr rbx, 0x20
    rbx = t29;

    // 0x18224bf94: shr rbx, cl
    rbx = t30;

    // 0x18224bf97: xor rbx, r11
    rbx = t31;

    // 0x18224bf9a: imul rbx, r10
    rbx = t32;

    // 0x18224bf9e: xor rbx, rdi
    rbx = t33;

    // 0x18224bfab: xor rcx, rbx
    rcx = t34;

    // 0x18224bfb8: or rcx, r9
    rcx = t35;

    // 0x18224bfbb: sete bl
    rbx = t36;

    // 0x18224bfc8: mov r10, r13
    r10 = v3013;

    // 0x18224bfcb: xor r10, r9
    r10 = t37;

    // 0x18224bfce: imul r10, r9
    r10 = t38;

    // 0x18224bfd2: mov rcx, r10
    rcx = v3208;

    // 0x18224bfd5: shr rcx, 0x3c
    rcx = t39;

    // 0x18224bfd9: mov r11, r10
    r11 = v3208;

    // 0x18224bfdc: shr r11, 0x20
    r11 = t40;

    // 0x18224bfe0: shr r11, cl
    r11 = t41;

    // 0x18224bfe3: xor r11, r10
    r11 = t42;

    // 0x18224bfe6: imul r11, r9
    r11 = t43;

    // 0x18224bfea: xor r11, rdi
    r11 = t44;

    // 0x18224bffa: mov r9, qword ptr [r12 + 0x160]
    r9 = v2048;

    // 0x18224c007: sete dl
    rdx = t45;

    // 0x18224c00a: and edx, ebx
    rdx = t46;

    // 0x18224c00c: imul rdx, r8
    rdx = t47;

    // 0x18224c014: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18224c018: add rcx, rdx
    rcx = t48;

    // 0x18224c047: mov r8, r9
    r8 = v3265;

    // 0x18224c04a: mov rcx, r9
    rcx = v3265;

    // 0x18224c04d: shr rcx, 0x24
    rcx = t49;

    // 0x18224c056: mov ebx, ecx
    rbx = t50;

    // 0x18224c058: or ebx, edi
    rbx = t51;

    // 0x18224c05a: dec r9
    r9 = t52;

    // 0x18224c05d: mov r11, r8
    r11 = v3357;

    // 0x18224c071: and r9, r10
    r9 = t53;

    // 0x18224c07a: setne r8b
    r8 = t54;

    // 0x18224c07e: add r8d, ecx
    r8 = t55;

    // 0x18224c081: and r10, r11
    r10 = t56;

    // 0x18224c087: sbb r8d, ebx
    r8 = t57;

    // 0x18224c08a: add r8d, edi
    r8 = t58;

    // 0x18224c08d: shl r8, 0x24
    r8 = t59;

    // 0x18224c091: or r8, r10
    r8 = t60;

    // 0x18224c0ab: mov rdx, r12
    rdx = v2673;

    // 0x18224c0ae: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x18224c0c0: mov r11, rax
    r11 = v3515;

    // 0x18224c0c3: xor r11, r10
    r11 = v3517;

    // 0x18224c0ca: mov rcx, r11
    rcx = v3528;

    // 0x18224c0d1: mov r9, r11
    r9 = v3528;

    // 0x18224c0e5: mov rbx, rax
    rbx = v3515;

    // 0x18224c0e8: xor rbx, r15
    rbx = v3557;

    // 0x18224c0ef: mov rcx, rbx
    rcx = v3568;

    // 0x18224c0f6: mov r13, rbx
    r13 = v3568;

    // 0x18224c128: mov r11, rax
    r11 = v3515;

    // 0x18224c12b: xor r11, r9
    r11 = v3635;

    // 0x18224c132: mov rcx, r11
    rcx = v3646;

    // 0x18224c139: mov rbx, r11
    rbx = v3646;

    // 0x18224c171: mov r9, qword ptr [rbp - 0x28]
    r9 = v3279;

    // 0x18224c175: sub r12, r9
    r12 = t61;

    // 0x18224c178: imul r12, r11
    r12 = v3726;

    // 0x18224c18c: mov r11, rax
    r11 = v3515;

    // 0x18224c18f: xor r11, r10
    r11 = v3747;

    // 0x18224c196: mov rcx, r11
    rcx = v3758;

    // 0x18224c19d: mov r15, r11
    r15 = v3758;

    // 0x18224c1ab: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2049;

    // 0x18224c1b3: mov rcx, qword ptr [rdx + 0x168]
    rcx = v2051;

    // 0x18224c1be: mov rcx, qword ptr [rdx + 0x190]
    rcx = v2652;

    // 0x18224c1d0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2881;

    // 0x18224c200: mov rdi, rdx
    rdi = v3893;

    // 0x18224c211: mov rsi, rax
    rsi = v3515;

    // 0x18224c214: xor rsi, rdx
    rsi = v3913;

    // 0x18224c21b: mov rcx, rsi
    rcx = v3924;

    // 0x18224c222: mov r11, rsi
    r11 = v3924;

    // 0x18224c236: mov rbx, r9
    rbx = v3724;

    // 0x18224c239: sub r11, r9
    r11 = t62;

    // 0x18224c23c: mov rcx, r11
    rcx = v3973;

    // 0x18224c23f: sub rcx, r12
    rcx = t63;

    // 0x18224c24c: add rdx, rcx
    rdx = t64;

    // 0x18224c253: mov r13, rdx
    r13 = v4001;

    // 0x18224c264: mov r14, qword ptr [rbp - 0x20]
    r14 = v2796;

    // 0x18224c278: mov r10, rax
    r10 = v3515;

    // 0x18224c27b: xor r10, rsi
    r10 = v4032;

    // 0x18224c282: mov rcx, r10
    rcx = v4043;

    // 0x18224c289: mov rdi, r10
    rdi = v4043;

    // 0x18224c297: mov r9, qword ptr [rbp - 0x10]
    r9 = v3342;

    // 0x18224c2b0: mov r9, rax
    r9 = v3515;

    // 0x18224c2b3: mov r8, rax
    r8 = v3515;

    // 0x18224c2b6: xor r8, rsi
    r8 = v4098;

    // 0x18224c2bd: mov rcx, r8
    rcx = v4111;

    // 0x18224c2c4: mov rax, r8
    rax = v4111;

    // 0x18224c2ef: mov r8, r9
    r8 = v4100;

    // 0x18224c2f2: xor r8, rdi
    r8 = v4167;

    // 0x18224c2f9: mov rcx, r8
    rcx = v4178;

    // 0x18224c300: mov r10, r8
    r10 = v4178;

    // 0x18224c307: shr r10, cl
    r10 = v4193;

    // 0x18224c327: lea r15, [rbx + r12]
    r15 = t65;

    // 0x18224c32b: add r15, r13
    r15 = v4243;

    // 0x18224c338: sub r14, r15
    r14 = t66;

    // 0x18224c358: mov r10, r9
    r10 = v4100;

    // 0x18224c35f: xor r10, rdi
    r10 = v4289;

    // 0x18224c366: mov rcx, r10
    rcx = v4311;

    // 0x18224c36d: mov r13, r10
    r13 = v4311;

    // 0x18224c396: mov r8, rdx
    r8 = v4382;

    // 0x18224c3a3: mov rdi, r9
    rdi = v4100;

    // 0x18224c3a6: xor rdi, rdx
    rdi = v4386;

    // 0x18224c3ad: mov rcx, rdi
    rcx = v4397;

    // 0x18224c3b4: mov r10, rdi
    r10 = v4397;

    // 0x18224c3d3: sub r10, r15
    r10 = t67;

    // 0x18224c3d6: sub r10, r14
    r10 = v4464;

    // 0x18224c3e3: add r9, r10
    r9 = t68;

    // 0x18224c3f0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3013;

    // 0x18224c3f4: mov r10, rdi
    r10 = v4492;

    // 0x18224c3f7: xor r10, rax
    r10 = t69;

    // 0x18224c3fa: imul r10, rax
    r10 = t70;

    // 0x18224c3fe: mov rcx, r10
    rcx = v4503;

    // 0x18224c401: shr rcx, 0x3c
    rcx = t71;

    // 0x18224c405: mov rdx, r10
    rdx = v4503;

    // 0x18224c408: shr rdx, 0x20
    rdx = t72;

    // 0x18224c40c: shr rdx, cl
    rdx = t73;

    // 0x18224c41b: add rcx, r15
    rcx = v4245;

    // 0x18224c428: sub r8, rcx
    r8 = t74;

    // 0x18224c42b: xor rdx, r10
    rdx = t75;

    // 0x18224c42e: imul rdx, rax
    rdx = t76;

    // 0x18224c43c: mov r10, rdi
    r10 = v4492;

    // 0x18224c43f: xor r10, rax
    r10 = t77;

    // 0x18224c442: imul r10, rax
    r10 = t78;

    // 0x18224c446: mov rcx, r10
    rcx = v4589;

    // 0x18224c449: shr rcx, 0x3c
    rcx = t79;

    // 0x18224c44d: mov r13, r10
    r13 = v4589;

    // 0x18224c450: shr r13, 0x20
    r13 = t80;

    // 0x18224c454: shr r13, cl
    r13 = t81;

    // 0x18224c457: xor r13, r10
    r13 = t82;

    // 0x18224c45a: imul r13, rax
    r13 = t83;

    // 0x18224c45e: xor r13, rdx
    r13 = t84;

    // 0x18224c46b: xor rsi, r13
    rsi = t85;

    // 0x18224c478: mov rax, rdi
    rax = v4492;

    // 0x18224c47b: xor rax, r10
    rax = t86;

    // 0x18224c47e: imul rax, r10
    rax = t87;

    // 0x18224c482: mov rcx, rax
    rcx = v4656;

    // 0x18224c485: shr rcx, 0x3c
    rcx = t88;

    // 0x18224c489: mov r13, rax
    r13 = v4656;

    // 0x18224c48c: shr r13, 0x20
    r13 = t89;

    // 0x18224c490: shr r13, cl
    r13 = t90;

    // 0x18224c493: xor r13, rax
    r13 = t91;

    // 0x18224c496: imul r13, r10
    r13 = t92;

    // 0x18224c49a: xor r13, rdx
    r13 = t93;

    // 0x18224c4a7: xor rax, r13
    rax = t94;

    // 0x18224c4aa: mov r10, qword ptr [rbp - 0x70]
    r10 = v2831;

    // 0x18224c4bf: or rax, rsi
    rax = t95;

    // 0x18224c4c2: sete bl
    rbx = t96;

    // 0x18224c4c5: and bl, r10b
    rbx = t97;

    // 0x18224c4d2: mov r10, rdi
    r10 = v4492;

    // 0x18224c4d5: xor r10, rsi
    r10 = t98;

    // 0x18224c4d8: imul r10, rsi
    r10 = t99;

    // 0x18224c4dc: mov rcx, r10
    rcx = v4767;

    // 0x18224c4df: shr rcx, 0x3c
    rcx = t100;

    // 0x18224c4e3: mov r13, r10
    r13 = v4767;

    // 0x18224c4e6: shr r13, 0x20
    r13 = t101;

    // 0x18224c4ea: shr r13, cl
    r13 = t102;

    // 0x18224c4ed: xor r13, r10
    r13 = t103;

    // 0x18224c4f0: imul r13, rsi
    r13 = t104;

    // 0x18224c4f4: xor r13, rdx
    r13 = t105;

    // 0x18224c507: sete r10b
    r10 = t106;

    // 0x18224c515: xor rdi, rsi
    rdi = t107;

    // 0x18224c518: imul rdi, rsi
    rdi = t108;

    // 0x18224c51c: mov rcx, rdi
    rcx = v4842;

    // 0x18224c51f: shr rcx, 0x3c
    rcx = t109;

    // 0x18224c523: mov r13, rdi
    r13 = v4842;

    // 0x18224c526: shr r13, 0x20
    r13 = t110;

    // 0x18224c52a: shr r13, cl
    r13 = t111;

    // 0x18224c533: xor r13, rdi
    r13 = t112;

    // 0x18224c536: imul r13, rsi
    r13 = t113;

    // 0x18224c53a: xor r13, rdx
    r13 = t114;

    // 0x18224c53d: sub r13, r15
    r13 = t115;

    // 0x18224c540: sub r13, r14
    r13 = v4898;

    // 0x18224c543: sub r13, r9
    r13 = v4906;

    // 0x18224c546: sub r13, r8
    r13 = v4914;

    // 0x18224c553: add rcx, r13
    rcx = t116;

    // 0x18224c556: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3296;

    // 0x18224c55d: add r12, rbx
    r12 = t117;

    // 0x18224c560: add r12, qword ptr [rbp - 0x50]
    r12 = v4942;

    // 0x18224c564: add r12, qword ptr [rbp - 0x40]
    r12 = v4950;

    // 0x18224c568: add r12, r8
    r12 = v4958;

    // 0x18224c575: add rax, r12
    rax = t118;

    // 0x18224c57c: add rax, rcx
    rax = v4976;

    // 0x18224c57f: mov r9, qword ptr [rbp - 0x20]
    r9 = v2796;

    // 0x18224c59e: or rdx, r10
    rdx = v5020;

    // 0x18224c5a1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3357;

    // 0x18224c5a8: mov rsi, r14
    rsi = v5034;

    // 0x18224c5ab: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3798;

    // 0x18224c5af: sub rsi, rdi
    rsi = t119;

    // 0x18224c5b2: imul rsi, rdx
    rsi = v5040;

    // 0x18224c5b6: add rsi, rdi
    rsi = t120;

    // 0x18224c5b9: mov r12, qword ptr [rbp - 0x48]
    r12 = v4100;

    // 0x18224c5bd: sub r12, rdi
    r12 = t121;

    // 0x18224c5c0: imul r12, rdx
    r12 = v5062;

    // 0x18224c5c4: add r12, rdi
    r12 = t122;

    // 0x18224c5c7: sub rdi, rcx
    rdi = t123;

    // 0x18224c5d4: add r8, rdi
    r8 = t124;

    // 0x18224c5e4: imul r8, rdx
    r8 = v5092;

    // 0x18224c5e8: add rdi, r8
    rdi = t125;

    // 0x18224c5eb: mov r15, qword ptr [rbp - 0x78]
    r15 = v3513;

    // 0x18224c603: mov r8, qword ptr [rbp - 0x30]
    r8 = v3013;

    // 0x18224c607: sub r8, rcx
    r8 = t126;

    // 0x18224c614: add rdi, r8
    rdi = t127;

    // 0x18224c624: imul rdi, rdx
    rdi = v5167;

    // 0x18224c628: add r8, rdi
    r8 = t128;

    // 0x18224c639: mov rcx, r9
    rcx = v4996;

    // 0x18224c652: shr r14, cl
    r14 = t129;

    // 0x18224c65c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3811;

    // 0x18224c660: sub rsi, r14
    rsi = t130;

    // 0x18224c663: imul rsi, rdx
    rsi = v5263;

    // 0x18224c667: add rsi, r14
    rsi = t131;

    // 0x18224c678: mov r12, r15
    r12 = v5122;

    // 0x18224c692: sub rsi, qword ptr [rbp - 0x28]
    rsi = t132;

    // 0x18224c696: mov r9, qword ptr [rbp - 0x98]
    r9 = v3704;

    // 0x18224c69d: imul rsi, r9
    rsi = v5327;

    // 0x18224c6a1: sub r11, rsi
    r11 = t133;

    // 0x18224c6ae: add rdi, r11
    rdi = t134;

    // 0x18224c6b1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3893;

    // 0x18224c6b9: or rcx, r9
    rcx = v5335;

    // 0x18224c6c9: imul rdx, rcx
    rdx = v5317;

    // 0x18224c6d7: mov rdx, rbx
    rdx = v4940;

    // 0x18224c6da: mov r8, qword ptr [rbp - 0x90]
    r8 = v3824;

    // 0x18224c6e1: add rdx, r8
    rdx = t135;

    // 0x18224c6e4: add rdx, rsi
    rdx = t136;

    // 0x18224c6e7: mov rsi, rdx
    rsi = v5417;

    // 0x18224c6f4: add rdx, rsi
    rdx = t137;

    // 0x18224c6f7: add rdx, rdi
    rdx = v5429;

    // 0x18224c701: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4428;

    // 0x18224c705: or rdi, qword ptr [rbp - 0x10]
    rdi = v4263;

    // 0x18224c713: imul rdx, rcx
    rdx = v5465;

    // 0x18224c721: imul rcx, rsi
    rcx = v5471;

    // 0x18224c736: or r10, qword ptr [rbp - 0x58]
    r10 = v4723;

    // 0x18224c73a: sub rcx, rsi
    rcx = v5473;

    // 0x18224c751: add rdx, rsi
    rdx = v5520;

    // 0x18224c754: add rdx, rdi
    rdx = v5528;

    // 0x18224c764: add rcx, rax
    rcx = t138;

    // 0x18224c76e: pop rbp
    rbp = v2057;

    // 0x18221a1a8: mov rax, qword ptr [r12 + 0x198]
    rax = v5386;

    // 0x18221a1b0: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5437;

    // 0x18221a1bf: mov rsp, r12
    rsp = v5305;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t139;
    zmm0 = t140;
    zmm0 = t141;
    zmm0 = t142;
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;

    // 0x18221a1f6: mov r12, rsp
    r12 = v6382;

    // 0x18225cd95: mov rax, qword ptr [r12]
    rax = v4988;

    // 0x18225cda3: add rcx, rax
    rcx = t149;

    // 0x18225cdb4: add rdx, rax
    rdx = t150;

    // 0x18225cdbf: add rcx, qword ptr [r12 + 0x190]
    rcx = t151;

    // 0x18225cdd1: add rax, rcx
    rax = t152;

    // 0x18224be3f: mov rbp, rsp
    rbp = v6474;

    // 0x18224be49: mov rbx, qword ptr [r12 + 0x68]
    rbx = v5189;

    // 0x18224be56: mov r14, qword ptr [r12 + 0x198]
    r14 = v6435;

    // 0x18224be7e: seta sil
    rsi = t153;

    // 0x18224be82: mov r15, rsi
    r15 = v6533;

    // 0x18224be8f: xor rcx, r14
    rcx = t154;

    // 0x18224be99: add rcx, rax
    rcx = t155;

    // 0x18224bea6: add rsi, rcx
    rsi = t156;

    // 0x18224beb3: xor rcx, r14
    rcx = t157;

    // 0x18224bec0: add rdx, rcx
    rdx = t158;

    // 0x18224bed1: mov rdi, rbx
    rdi = v6496;

    // 0x18224bed4: xor rdi, r8
    rdi = t159;

    // 0x18224bed7: imul rdi, r8
    rdi = t160;

    // 0x18224bedb: mov rcx, rdi
    rcx = v6615;

    // 0x18224bede: shr rcx, 0x3c
    rcx = t161;

    // 0x18224bee2: mov r9, rdi
    r9 = v6615;

    // 0x18224bee5: shr r9, 0x20
    r9 = t162;

    // 0x18224bee9: shr r9, cl
    r9 = t163;

    // 0x18224beec: xor r9, rdi
    r9 = t164;

    // 0x18224bef9: mov r11, rbx
    r11 = v6496;

    // 0x18224befc: xor r11, r10
    r11 = t165;

    // 0x18224beff: imul r11, r10
    r11 = t166;

    // 0x18224bf03: mov rcx, r11
    rcx = v6662;

    // 0x18224bf06: shr rcx, 0x3c
    rcx = t167;

    // 0x18224bf0a: mov rdi, r11
    rdi = v6662;

    // 0x18224bf0d: shr rdi, 0x20
    rdi = t168;

    // 0x18224bf11: shr rdi, cl
    rdi = t169;

    // 0x18224bf14: imul r9, r8
    r9 = t170;

    // 0x18224bf18: xor rdi, r11
    rdi = t171;

    // 0x18224bf1b: imul rdi, r10
    rdi = t172;

    // 0x18224bf1f: xor r9, rdi
    r9 = t173;

    // 0x18224bf2c: mov r11, rbx
    r11 = v6496;

    // 0x18224bf2f: mov r13, rbx
    r13 = v6496;

    // 0x18224bf32: xor r11, r10
    r11 = t174;

    // 0x18224bf35: imul r11, r10
    r11 = t175;

    // 0x18224bf39: mov rcx, r11
    rcx = v6726;

    // 0x18224bf3c: shr rcx, 0x3c
    rcx = t176;

    // 0x18224bf40: mov rbx, r11
    rbx = v6726;

    // 0x18224bf43: shr rbx, 0x20
    rbx = t177;

    // 0x18224bf47: shr rbx, cl
    rbx = t178;

    // 0x18224bf54: add r8, r9
    r8 = t179;

    // 0x18224bf57: xor rbx, r11
    rbx = t180;

    // 0x18224bf5a: imul rbx, r10
    rbx = t181;

    // 0x18224bf5e: xor rbx, rdi
    rbx = t182;

    // 0x18224bf6b: xor r9, rbx
    r9 = t183;

    // 0x18224bf78: mov r11, r13
    r11 = v6717;

    // 0x18224bf7f: xor r11, r10
    r11 = t184;

    // 0x18224bf82: imul r11, r10
    r11 = t185;

    // 0x18224bf86: mov rcx, r11
    rcx = v6814;

    // 0x18224bf89: shr rcx, 0x3c
    rcx = t186;

    // 0x18224bf8d: mov rbx, r11
    rbx = v6814;

    // 0x18224bf90: shr rbx, 0x20
    rbx = t187;

    // 0x18224bf94: shr rbx, cl
    rbx = t188;

    // 0x18224bf97: xor rbx, r11
    rbx = t189;

    // 0x18224bf9a: imul rbx, r10
    rbx = t190;

    // 0x18224bf9e: xor rbx, rdi
    rbx = t191;

    // 0x18224bfab: xor rcx, rbx
    rcx = t192;

    // 0x18224bfb2: imul rsi, r15
    rsi = t193;

    // 0x18224bfb8: or rcx, r9
    rcx = t194;

    // 0x18224bfbb: sete bl
    rbx = t195;

    // 0x18224bfc8: mov r10, r13
    r10 = v6717;

    // 0x18224bfcb: xor r10, r9
    r10 = t196;

    // 0x18224bfce: imul r10, r9
    r10 = t197;

    // 0x18224bfd2: mov rcx, r10
    rcx = v6912;

    // 0x18224bfd5: shr rcx, 0x3c
    rcx = t198;

    // 0x18224bfd9: mov r11, r10
    r11 = v6912;

    // 0x18224bfdc: shr r11, 0x20
    r11 = t199;

    // 0x18224bfe0: shr r11, cl
    r11 = t200;

    // 0x18224bfe3: xor r11, r10
    r11 = t201;

    // 0x18224bfe6: imul r11, r9
    r11 = t202;

    // 0x18224bfea: xor r11, rdi
    r11 = t203;

    // 0x18224bffa: mov r9, qword ptr [r12 + 0x160]
    r9 = v5052;

    // 0x18224c007: sete dl
    rdx = t204;

    // 0x18224c00a: and edx, ebx
    rdx = t205;

    // 0x18224c00c: imul rdx, r8
    rdx = t206;

    // 0x18224c014: mov rcx, qword ptr [r12]
    rcx = v6414;

    // 0x18224c018: add rcx, rdx
    rcx = t207;

    // 0x18224c02c: xor rcx, r14
    rcx = t208;

    // 0x18224c02f: add rcx, rax
    rcx = t209;

    // 0x18224c03c: add rax, rcx
    rax = t210;

    // 0x18224c03f: imul rax, r15
    rax = t211;

    // 0x18224c047: mov r8, r9
    r8 = v6969;

    // 0x18224c04a: mov rcx, r9
    rcx = v6969;

    // 0x18224c04d: shr rcx, 0x24
    rcx = t212;

    // 0x18224c056: mov ebx, ecx
    rbx = t213;

    // 0x18224c058: or ebx, edi
    rbx = t214;

    // 0x18224c05a: dec r9
    r9 = t215;

    // 0x18224c05d: mov r11, r8
    r11 = v7061;

    // 0x18224c071: and r9, r10
    r9 = t216;

    // 0x18224c07a: setne r8b
    r8 = t217;

    // 0x18224c07e: add r8d, ecx
    r8 = t218;

    // 0x18224c081: and r10, r11
    r10 = t219;

    // 0x18224c087: sbb r8d, ebx
    r8 = t220;

    // 0x18224c08a: add r8d, edi
    r8 = t221;

    // 0x18224c08d: shl r8, 0x24
    r8 = t222;

    // 0x18224c091: or r8, r10
    r8 = t223;

    // 0x18224c0a7: seta dil
    rdi = t224;

    // 0x18224c0ab: mov rdx, r12
    rdx = v6391;

    // 0x18224c0ae: mov rax, qword ptr [r12 + 0x188]
    rax = v5074;

    // 0x18224c0c0: mov r11, rax
    r11 = v7219;

    // 0x18224c0c3: xor r11, r10
    r11 = t225;

    // 0x18224c0c6: imul r11, r10
    r11 = t226;

    // 0x18224c0ca: mov rcx, r11
    rcx = v7232;

    // 0x18224c0cd: shr rcx, 0x3c
    rcx = t227;

    // 0x18224c0d1: mov r9, r11
    r9 = v7232;

    // 0x18224c0d4: shr r9, 0x20
    r9 = t228;

    // 0x18224c0d8: shr r9, cl
    r9 = t229;

    // 0x18224c0e5: mov rbx, rax
    rbx = v7219;

    // 0x18224c0e8: xor rbx, r15
    rbx = t230;

    // 0x18224c0eb: imul rbx, r15
    rbx = t231;

    // 0x18224c0ef: mov rcx, rbx
    rcx = v7272;

    // 0x18224c0f2: shr rcx, 0x3c
    rcx = t232;

    // 0x18224c0f6: mov r13, rbx
    r13 = v7272;

    // 0x18224c0f9: shr r13, 0x20
    r13 = t233;

    // 0x18224c0fd: shr r13, cl
    r13 = t234;

    // 0x18224c100: xor r9, r11
    r9 = t235;

    // 0x18224c103: imul r9, r10
    r9 = t236;

    // 0x18224c107: xor r13, rbx
    r13 = t237;

    // 0x18224c10a: imul r13, r15
    r13 = t238;

    // 0x18224c10e: xor r9, r13
    r9 = t239;

    // 0x18224c11b: xor r10, r9
    r10 = t240;

    // 0x18224c128: mov r11, rax
    r11 = v7219;

    // 0x18224c12b: xor r11, r9
    r11 = t241;

    // 0x18224c12e: imul r11, r9
    r11 = t242;

    // 0x18224c132: mov rcx, r11
    rcx = v7350;

    // 0x18224c135: shr rcx, 0x3c
    rcx = t243;

    // 0x18224c139: mov rbx, r11
    rbx = v7350;

    // 0x18224c13c: shr rbx, 0x20
    rbx = t244;

    // 0x18224c140: shr rbx, cl
    rbx = t245;

    // 0x18224c143: xor rbx, r11
    rbx = t246;

    // 0x18224c146: imul rbx, r9
    rbx = t247;

    // 0x18224c14a: xor rbx, r13
    rbx = t248;

    // 0x18224c157: xor rcx, rbx
    rcx = t249;

    // 0x18224c15a: mov r11d, r14d
    r11 = t250;

    // 0x18224c15d: and r11d, edi
    r11 = t251;

    // 0x18224c171: mov r9, qword ptr [rbp - 0x28]
    r9 = v6983;

    // 0x18224c175: sub r12, r9
    r12 = t252;

    // 0x18224c178: imul r12, r11
    r12 = t253;

    // 0x18224c17c: or rcx, r10
    rcx = t254;

    // 0x18224c17f: sete bl
    rbx = t255;

    // 0x18224c18c: mov r11, rax
    r11 = v7219;

    // 0x18224c18f: xor r11, r10
    r11 = t256;

    // 0x18224c192: imul r11, r10
    r11 = t257;

    // 0x18224c196: mov rcx, r11
    rcx = v7464;

    // 0x18224c199: shr rcx, 0x3c
    rcx = t258;

    // 0x18224c19d: mov r15, r11
    r15 = v7464;

    // 0x18224c1a0: shr r15, 0x20
    r15 = t259;

    // 0x18224c1a4: shr r15, cl
    r15 = t260;

    // 0x18224c1ab: mov rcx, qword ptr [rdx + 0x30]
    rcx = v5114;

    // 0x18224c1b3: mov rcx, qword ptr [rdx + 0x168]
    rcx = v5275;

    // 0x18224c1d0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6585;

    // 0x18224c1d8: xor r15, r11
    r15 = t261;

    // 0x18224c1db: imul r15, r10
    r15 = t262;

    // 0x18224c1df: and dil, bl
    rdi = t263;

    // 0x18224c1e2: xor r15, r13
    r15 = t264;

    // 0x18224c1f7: sete dl
    rdx = t265;

    // 0x18224c1fa: movzx ecx, dil
    rcx = t266;

    // 0x18224c1fe: and edx, ecx
    rdx = t267;

    // 0x18224c200: mov rdi, rdx
    rdi = v7602;

    // 0x18224c211: mov rsi, rax
    rsi = v7219;

    // 0x18224c214: xor rsi, rdx
    rsi = t268;

    // 0x18224c217: imul rsi, rdx
    rsi = t269;

    // 0x18224c21b: mov rcx, rsi
    rcx = v7633;

    // 0x18224c21e: shr rcx, 0x3c
    rcx = t270;

    // 0x18224c222: mov r11, rsi
    r11 = v7633;

    // 0x18224c225: shr r11, 0x20
    r11 = t271;

    // 0x18224c229: shr r11, cl
    r11 = t272;

    // 0x18224c22c: xor r11, rsi
    r11 = t273;

    // 0x18224c22f: imul r11, rdx
    r11 = t274;

    // 0x18224c233: xor r11, r13
    r11 = t275;

    // 0x18224c236: mov rbx, r9
    rbx = v7430;

    // 0x18224c239: sub r11, r9
    r11 = t276;

    // 0x18224c23c: mov rcx, r11
    rcx = v7682;

    // 0x18224c23f: sub rcx, r12
    rcx = t277;

    // 0x18224c24c: add rdx, rcx
    rdx = t278;

    // 0x18224c24f: imul rdx, rdi
    rdx = t279;

    // 0x18224c253: mov r13, rdx
    r13 = v7710;

    // 0x18224c264: mov r14, qword ptr [rbp - 0x20]
    r14 = v6500;

    // 0x18224c26b: seta dl
    rdx = t280;

    // 0x18224c278: mov r10, rax
    r10 = v7219;

    // 0x18224c27b: xor r10, rsi
    r10 = t281;

    // 0x18224c27e: imul r10, rsi
    r10 = t282;

    // 0x18224c282: mov rcx, r10
    rcx = v7752;

    // 0x18224c285: shr rcx, 0x3c
    rcx = t283;

    // 0x18224c289: mov rdi, r10
    rdi = v7752;

    // 0x18224c28c: shr rdi, 0x20
    rdi = t284;

    // 0x18224c290: shr rdi, cl
    rdi = t285;

    // 0x18224c297: mov r9, qword ptr [rbp - 0x10]
    r9 = v7046;

    // 0x18224c29f: xor rdi, r10
    rdi = t286;

    // 0x18224c2a2: imul rdi, rsi
    rdi = t287;

    // 0x18224c2b0: mov r9, rax
    r9 = v7219;

    // 0x18224c2b3: mov r8, rax
    r8 = v7219;

    // 0x18224c2b6: xor r8, rsi
    r8 = t288;

    // 0x18224c2b9: imul r8, rsi
    r8 = t289;

    // 0x18224c2bd: mov rcx, r8
    rcx = v7820;

    // 0x18224c2c0: shr rcx, 0x3c
    rcx = t290;

    // 0x18224c2c4: mov rax, r8
    rax = v7820;

    // 0x18224c2c7: shr rax, 0x20
    rax = t291;

    // 0x18224c2cb: shr rax, cl
    rax = t292;

    // 0x18224c2ce: xor rax, r8
    rax = t293;

    // 0x18224c2d1: imul rax, rsi
    rax = t294;

    // 0x18224c2d5: xor rdi, rax
    rdi = t295;

    // 0x18224c2e2: xor rsi, rdi
    rsi = t296;

    // 0x18224c2ef: mov r8, r9
    r8 = v7809;

    // 0x18224c2f2: xor r8, rdi
    r8 = t297;

    // 0x18224c2f5: imul r8, rdi
    r8 = t298;

    // 0x18224c2f9: mov rcx, r8
    rcx = v7887;

    // 0x18224c2fc: shr rcx, 0x3c
    rcx = t299;

    // 0x18224c300: mov r10, r8
    r10 = v7887;

    // 0x18224c303: shr r10, 0x20
    r10 = t300;

    // 0x18224c307: shr r10, cl
    r10 = t301;

    // 0x18224c30a: xor r10, r8
    r10 = t302;

    // 0x18224c30d: imul r10, rdi
    r10 = t303;

    // 0x18224c311: xor r10, rax
    r10 = t304;

    // 0x18224c31e: xor rcx, r10
    rcx = t305;

    // 0x18224c321: mov edi, r14d
    rdi = t306;

    // 0x18224c324: and dil, dl
    rdi = t307;

    // 0x18224c327: lea r15, [rbx + r12]
    r15 = t308;

    // 0x18224c32b: add r15, r13
    r15 = t309;

    // 0x18224c338: sub r14, r15
    r14 = t310;

    // 0x18224c33b: movzx edi, dil
    rdi = t311;

    // 0x18224c343: imul r14, rdi
    r14 = t312;

    // 0x18224c347: or rcx, rsi
    rcx = t313;

    // 0x18224c34a: sete sil
    rsi = t314;

    // 0x18224c358: mov r10, r9
    r10 = v7809;

    // 0x18224c35f: xor r10, rdi
    r10 = t315;

    // 0x18224c362: imul r10, rdi
    r10 = t316;

    // 0x18224c366: mov rcx, r10
    rcx = v8023;

    // 0x18224c369: shr rcx, 0x3c
    rcx = t317;

    // 0x18224c36d: mov r13, r10
    r13 = v8023;

    // 0x18224c370: shr r13, 0x20
    r13 = t318;

    // 0x18224c374: shr r13, cl
    r13 = t319;

    // 0x18224c377: xor r13, r10
    r13 = t320;

    // 0x18224c37a: imul r13, rdi
    r13 = t321;

    // 0x18224c37e: and sil, dl
    rsi = t322;

    // 0x18224c381: xor r13, rax
    r13 = t323;

    // 0x18224c393: sete dl
    rdx = t324;

    // 0x18224c396: mov r8, rdx
    r8 = v8094;

    // 0x18224c3a3: mov rdi, r9
    rdi = v7809;

    // 0x18224c3a6: xor rdi, rdx
    rdi = t325;

    // 0x18224c3a9: imul rdi, rdx
    rdi = t326;

    // 0x18224c3ad: mov rcx, rdi
    rcx = v8109;

    // 0x18224c3b0: shr rcx, 0x3c
    rcx = t327;

    // 0x18224c3b4: mov r10, rdi
    r10 = v8109;

    // 0x18224c3b7: shr r10, 0x20
    r10 = t328;

    // 0x18224c3bb: shr r10, cl
    r10 = t329;

    // 0x18224c3be: movzx ecx, sil
    rcx = t330;

    // 0x18224c3c2: and r8d, ecx
    r8 = t331;

    // 0x18224c3c9: xor r10, rdi
    r10 = t332;

    // 0x18224c3cc: imul r10, rdx
    r10 = t333;

    // 0x18224c3d0: xor r10, rax
    r10 = t334;

    // 0x18224c3d3: sub r10, r15
    r10 = t335;

    // 0x18224c3d6: sub r10, r14
    r10 = t336;

    // 0x18224c3e3: add r9, r10
    r9 = t337;

    // 0x18224c3f0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6717;

    // 0x18224c3f4: mov r10, rdi
    r10 = v8207;

    // 0x18224c3f7: xor r10, rax
    r10 = t338;

    // 0x18224c3fa: imul r10, rax
    r10 = t339;

    // 0x18224c3fe: mov rcx, r10
    rcx = v8218;

    // 0x18224c401: shr rcx, 0x3c
    rcx = t340;

    // 0x18224c405: mov rdx, r10
    rdx = v8218;

    // 0x18224c408: shr rdx, 0x20
    rdx = t341;

    // 0x18224c40c: shr rdx, cl
    rdx = t342;

    // 0x18224c40f: imul r9, r8
    r9 = t343;

    // 0x18224c413: lea rcx, [r14 + r9]
    rcx = t344;

    // 0x18224c41b: add rcx, r15
    rcx = t345;

    // 0x18224c428: sub r8, rcx
    r8 = t346;

    // 0x18224c42b: xor rdx, r10
    rdx = t347;

    // 0x18224c42e: imul rdx, rax
    rdx = t348;

    // 0x18224c43c: mov r10, rdi
    r10 = v8207;

    // 0x18224c43f: xor r10, rax
    r10 = t349;

    // 0x18224c442: imul r10, rax
    r10 = t350;

    // 0x18224c446: mov rcx, r10
    rcx = v8304;

    // 0x18224c449: shr rcx, 0x3c
    rcx = t351;

    // 0x18224c44d: mov r13, r10
    r13 = v8304;

    // 0x18224c450: shr r13, 0x20
    r13 = t352;

    // 0x18224c454: shr r13, cl
    r13 = t353;

    // 0x18224c457: xor r13, r10
    r13 = t354;

    // 0x18224c45a: imul r13, rax
    r13 = t355;

    // 0x18224c45e: xor r13, rdx
    r13 = t356;

    // 0x18224c46b: xor rsi, r13
    rsi = t357;

    // 0x18224c478: mov rax, rdi
    rax = v8207;

    // 0x18224c47b: xor rax, r10
    rax = t358;

    // 0x18224c47e: imul rax, r10
    rax = t359;

    // 0x18224c482: mov rcx, rax
    rcx = v8371;

    // 0x18224c485: shr rcx, 0x3c
    rcx = t360;

    // 0x18224c489: mov r13, rax
    r13 = v8371;

    // 0x18224c48c: shr r13, 0x20
    r13 = t361;

    // 0x18224c490: shr r13, cl
    r13 = t362;

    // 0x18224c493: xor r13, rax
    r13 = t363;

    // 0x18224c496: imul r13, r10
    r13 = t364;

    // 0x18224c49a: xor r13, rdx
    r13 = t365;

    // 0x18224c4a7: xor rax, r13
    rax = t366;

    // 0x18224c4aa: mov r10, qword ptr [rbp - 0x70]
    r10 = v6535;

    // 0x18224c4ae: mov ecx, r10d
    rcx = t367;

    // 0x18224c4b1: and cl, byte ptr [rbp - 0x20]
    rcx = t368;

    // 0x18224c4b4: movzx ecx, cl
    rcx = t369;

    // 0x18224c4bb: imul r8, rcx
    r8 = t370;

    // 0x18224c4bf: or rax, rsi
    rax = t371;

    // 0x18224c4c2: sete bl
    rbx = t372;

    // 0x18224c4c5: and bl, r10b
    rbx = t373;

    // 0x18224c4d2: mov r10, rdi
    r10 = v8207;

    // 0x18224c4d5: xor r10, rsi
    r10 = t374;

    // 0x18224c4d8: imul r10, rsi
    r10 = t375;

    // 0x18224c4dc: mov rcx, r10
    rcx = v8485;

    // 0x18224c4df: shr rcx, 0x3c
    rcx = t376;

    // 0x18224c4e3: mov r13, r10
    r13 = v8485;

    // 0x18224c4e6: shr r13, 0x20
    r13 = t377;

    // 0x18224c4ea: shr r13, cl
    r13 = t378;

    // 0x18224c4ed: xor r13, r10
    r13 = t379;

    // 0x18224c4f0: imul r13, rsi
    r13 = t380;

    // 0x18224c4f4: xor r13, rdx
    r13 = t381;

    // 0x18224c507: sete r10b
    r10 = t382;

    // 0x18224c515: xor rdi, rsi
    rdi = t383;

    // 0x18224c518: imul rdi, rsi
    rdi = t384;

    // 0x18224c51c: mov rcx, rdi
    rcx = v8560;

    // 0x18224c51f: shr rcx, 0x3c
    rcx = t385;

    // 0x18224c523: mov r13, rdi
    r13 = v8560;

    // 0x18224c526: shr r13, 0x20
    r13 = t386;

    // 0x18224c52a: shr r13, cl
    r13 = t387;

    // 0x18224c52d: movzx ecx, bl
    rcx = t388;

    // 0x18224c530: and r10d, ecx
    r10 = t389;

    // 0x18224c533: xor r13, rdi
    r13 = t390;

    // 0x18224c536: imul r13, rsi
    r13 = t391;

    // 0x18224c53a: xor r13, rdx
    r13 = t392;

    // 0x18224c53d: sub r13, r15
    r13 = t393;

    // 0x18224c540: sub r13, r14
    r13 = t394;

    // 0x18224c543: sub r13, r9
    r13 = t395;

    // 0x18224c546: sub r13, r8
    r13 = t396;

    // 0x18224c553: add rcx, r13
    rcx = t397;

    // 0x18224c556: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7000;

    // 0x18224c55d: add r12, rbx
    r12 = t398;

    // 0x18224c560: add r12, qword ptr [rbp - 0x50]
    r12 = t399;

    // 0x18224c564: add r12, qword ptr [rbp - 0x40]
    r12 = t400;

    // 0x18224c568: add r12, r8
    r12 = t401;

    // 0x18224c575: add rax, r12
    rax = t402;

    // 0x18224c578: imul rcx, r10
    rcx = t403;

    // 0x18224c57c: add rax, rcx
    rax = t404;

    // 0x18224c57f: mov r9, qword ptr [rbp - 0x20]
    r9 = v6500;

    // 0x18224c583: mov edx, r9d
    rdx = t405;

    // 0x18224c586: not dl
    rdx = t406;

    // 0x18224c588: or dl, byte ptr [rbp - 1]
    rdx = t407;

    // 0x18224c595: xor rcx, r9
    rcx = t408;

    // 0x18224c598: movzx edx, dl
    rdx = t409;

    // 0x18224c59b: and edx, 1
    rdx = t410;

    // 0x18224c59e: or rdx, r10
    rdx = t411;

    // 0x18224c5a1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7061;

    // 0x18224c5a8: mov rsi, r14
    rsi = v8759;

    // 0x18224c5ab: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7504;

    // 0x18224c5af: sub rsi, rdi
    rsi = t412;

    // 0x18224c5b2: imul rsi, rdx
    rsi = t413;

    // 0x18224c5b6: add rsi, rdi
    rsi = t414;

    // 0x18224c5b9: mov r12, qword ptr [rbp - 0x48]
    r12 = v7809;

    // 0x18224c5bd: sub r12, rdi
    r12 = t415;

    // 0x18224c5c0: imul r12, rdx
    r12 = t416;

    // 0x18224c5c4: add r12, rdi
    r12 = t417;

    // 0x18224c5c7: sub rdi, rcx
    rdi = t418;

    // 0x18224c5d4: add r8, rdi
    r8 = t419;

    // 0x18224c5e1: add rdi, rcx
    rdi = t420;

    // 0x18224c5e4: imul r8, rdx
    r8 = t421;

    // 0x18224c5e8: add rdi, r8
    rdi = t422;

    // 0x18224c5eb: mov r15, qword ptr [rbp - 0x78]
    r15 = v7217;

    // 0x18224c600: xor rcx, r9
    rcx = t423;

    // 0x18224c603: mov r8, qword ptr [rbp - 0x30]
    r8 = v6717;

    // 0x18224c607: sub r8, rcx
    r8 = t424;

    // 0x18224c614: add rdi, r8
    rdi = t425;

    // 0x18224c621: add r8, rcx
    r8 = t426;

    // 0x18224c624: imul rdi, rdx
    rdi = t427;

    // 0x18224c628: add r8, rdi
    r8 = t428;

    // 0x18224c639: mov rcx, r9
    rcx = v8717;

    // 0x18224c63c: xor r8, r9
    r8 = t429;

    // 0x18224c649: xor rdi, r9
    rdi = t430;

    // 0x18224c64c: xor cl, 0x79
    rcx = t431;

    // 0x18224c64f: add cl, 0x74
    rcx = t432;

    // 0x18224c652: shr r14, cl
    r14 = t433;

    // 0x18224c65c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7517;

    // 0x18224c660: sub rsi, r14
    rsi = t434;

    // 0x18224c663: imul rsi, rdx
    rsi = t435;

    // 0x18224c667: add rsi, r14
    rsi = t436;

    // 0x18224c678: mov r12, r15
    r12 = v8847;

    // 0x18224c67b: sub rdi, r8
    rdi = t437;

    // 0x18224c688: add rdx, rdi
    rdx = t438;

    // 0x18224c692: sub rsi, qword ptr [rbp - 0x28]
    rsi = t439;

    // 0x18224c696: mov r9, qword ptr [rbp - 0x98]
    r9 = v7410;

    // 0x18224c69d: imul rsi, r9
    rsi = t440;

    // 0x18224c6a1: sub r11, rsi
    r11 = t441;

    // 0x18224c6ae: add rdi, r11
    rdi = t442;

    // 0x18224c6b1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7602;

    // 0x18224c6b5: imul rdi, rcx
    rdi = t443;

    // 0x18224c6b9: or rcx, r9
    rcx = t444;

    // 0x18224c6c6: add r9, r8
    r9 = t445;

    // 0x18224c6c9: imul rdx, rcx
    rdx = t446;

    // 0x18224c6cd: add r9, rdx
    r9 = t447;

    // 0x18224c6d7: mov rdx, rbx
    rdx = v8661;

    // 0x18224c6da: mov r8, qword ptr [rbp - 0x90]
    r8 = v7530;

    // 0x18224c6e1: add rdx, r8
    rdx = t448;

    // 0x18224c6e4: add rdx, rsi
    rdx = t449;

    // 0x18224c6e7: mov rsi, rdx
    rsi = v9142;

    // 0x18224c6f4: add rdx, rsi
    rdx = t450;

    // 0x18224c6f7: add rdx, rdi
    rdx = t451;

    // 0x18224c701: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8143;

    // 0x18224c705: or rdi, qword ptr [rbp - 0x10]
    rdi = t452;

    // 0x18224c713: imul rdx, rcx
    rdx = t453;

    // 0x18224c721: imul rcx, rsi
    rcx = t454;

    // 0x18224c72f: add rsi, rcx
    rsi = t455;

    // 0x18224c732: imul rsi, rdi
    rsi = t456;

    // 0x18224c736: or r10, qword ptr [rbp - 0x58]
    r10 = t457;

    // 0x18224c73a: sub rcx, rsi
    rcx = t458;

    // 0x18224c747: add rdi, rcx
    rdi = t459;

    // 0x18224c74a: imul rdi, r10
    rdi = t460;

    // 0x18224c74e: add rdx, r8
    rdx = t461;

    // 0x18224c751: add rdx, rsi
    rdx = t462;

    // 0x18224c754: add rdx, rdi
    rdx = t463;

    // 0x18224c761: add rcx, rdx
    rcx = t464;

    // 0x18224c764: add rcx, rax
    rcx = t465;

    // 0x18224c76e: pop rbp
    rbp = v5570;

    // 0x18221f144: mov rsp, r12
    rsp = v9030;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v8839;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v8914;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a24e: mov r10, qword ptr [rsp + 0x98]
    r10 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a29b: mov r11, qword ptr [rsp + 0x118]
    r11 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v8777;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v9000;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v8799;

    // 0x18221f154: ret
    rsp = 0x7fff001ff040;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t466;
    *(uint8_t*)0x7fff001fee4e = t467;
    *(uint8_t*)0x7fff001fee4d = t468;
    *(uint8_t*)0x7fff001fee4c = t469;
    *(uint8_t*)0x7fff001fee4b = t470;
    *(uint8_t*)0x7fff001fee4a = t471;
    *(uint8_t*)0x7fff001fee49 = t472;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t473;
    *(uint8_t*)0x7fff001fee6e = t474;
    *(uint8_t*)0x7fff001fee6d = t475;
    *(uint8_t*)0x7fff001fee6c = t476;
    *(uint8_t*)0x7fff001fee6b = t477;
    *(uint8_t*)0x7fff001fee6a = t478;
    *(uint8_t*)0x7fff001fee69 = t479;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t487;
    *(uint8_t*)0x7fff001fee7e = t488;
    *(uint8_t*)0x7fff001fee7d = t489;
    *(uint8_t*)0x7fff001fee7c = t490;
    *(uint8_t*)0x7fff001fee7b = t491;
    *(uint8_t*)0x7fff001fee7a = t492;
    *(uint8_t*)0x7fff001fee79 = t493;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t494;
    *(uint8_t*)0x7fff001fee96 = t495;
    *(uint8_t*)0x7fff001fee95 = t496;
    *(uint8_t*)0x7fff001fee94 = t497;
    *(uint8_t*)0x7fff001fee93 = t498;
    *(uint8_t*)0x7fff001fee92 = t499;
    *(uint8_t*)0x7fff001fee91 = t500;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t501;
    *(uint8_t*)0x7fff001feeae = t502;
    *(uint8_t*)0x7fff001feead = t503;
    *(uint8_t*)0x7fff001feeac = t504;
    *(uint8_t*)0x7fff001feeab = t505;
    *(uint8_t*)0x7fff001feeaa = t506;
    *(uint8_t*)0x7fff001feea9 = t507;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t508;
    *(uint8_t*)0x7fff001fef1e = t509;
    *(uint8_t*)0x7fff001fef1d = t510;
    *(uint8_t*)0x7fff001fef1c = t511;
    *(uint8_t*)0x7fff001fef1b = t512;
    *(uint8_t*)0x7fff001fef1a = t513;
    *(uint8_t*)0x7fff001fef19 = t514;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t515;
    *(uint8_t*)0x7fff001fef5e = t516;
    *(uint8_t*)0x7fff001fef5d = t517;
    *(uint8_t*)0x7fff001fef5c = t518;
    *(uint8_t*)0x7fff001fef5b = t519;
    *(uint8_t*)0x7fff001fef5a = t520;
    *(uint8_t*)0x7fff001fef59 = t521;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t522;
    *(uint8_t*)0x7fff001fef76 = t523;
    *(uint8_t*)0x7fff001fef75 = t524;
    *(uint8_t*)0x7fff001fef74 = t525;
    *(uint8_t*)0x7fff001fef73 = t526;
    *(uint8_t*)0x7fff001fef72 = t527;
    *(uint8_t*)0x7fff001fef71 = t528;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t529;
    *(uint8_t*)0x7fff001fefa6 = t530;
    *(uint8_t*)0x7fff001fefa5 = t531;
    *(uint8_t*)0x7fff001fefa4 = t532;
    *(uint8_t*)0x7fff001fefa3 = t533;
    *(uint8_t*)0x7fff001fefa2 = t534;
    *(uint8_t*)0x7fff001fefa1 = t535;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t536;
    *(uint8_t*)0x7fff001fefae = t537;
    *(uint8_t*)0x7fff001fefad = t538;
    *(uint8_t*)0x7fff001fefac = t539;
    *(uint8_t*)0x7fff001fefab = t540;
    *(uint8_t*)0x7fff001fefaa = t541;
    *(uint8_t*)0x7fff001fefa9 = t542;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221fb60: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c7f4a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c7f5b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18224be3e: push rbp
    *(uint8_t*)0x7fff001fee37 = t522;
    *(uint8_t*)0x7fff001fee36 = t523;
    *(uint8_t*)0x7fff001fee35 = t524;
    *(uint8_t*)0x7fff001fee34 = t525;
    *(uint8_t*)0x7fff001fee33 = t526;
    *(uint8_t*)0x7fff001fee32 = t527;
    *(uint8_t*)0x7fff001fee31 = t528;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18224be68: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbf526a30f0ec5f2d;

    // 0x18224be7b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbf526a30f0ec5f2e;

    // 0x18224bec3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2881;

    // 0x18224bf7b: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t543;
    *(uint8_t*)0x7fff001fee06 = t544;
    *(uint8_t*)0x7fff001fee05 = t545;
    *(uint8_t*)0x7fff001fee04 = t546;
    *(uint8_t*)0x7fff001fee03 = t547;
    *(uint8_t*)0x7fff001fee02 = t548;
    *(uint8_t*)0x7fff001fee01 = t549;
    *(uint64_t*)0x7fff001fee00 = v3013;

    // 0x18224bfae: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x18224bff7: cmp r11, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x18224c00a: and edx, ebx
    *(bytes<0>*)<sym> = t551;

    // 0x18224c010: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t552;
    *(uint8_t*)0x7fff001fee0e = t553;
    *(uint8_t*)0x7fff001fee0d = t554;
    *(uint8_t*)0x7fff001fee0c = t555;
    *(uint8_t*)0x7fff001fee0b = t556;
    *(uint8_t*)0x7fff001fee0a = t557;
    *(uint8_t*)0x7fff001fee09 = t558;
    *(uint64_t*)0x7fff001fee08 = v3279;

    // 0x18224c01b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t559;
    *(uint8_t*)0x7fff001fedae = t560;
    *(uint8_t*)0x7fff001fedad = t561;
    *(uint8_t*)0x7fff001fedac = t562;
    *(uint8_t*)0x7fff001fedab = t563;
    *(uint8_t*)0x7fff001fedaa = t564;
    *(uint8_t*)0x7fff001feda9 = t565;
    *(uint64_t*)0x7fff001feda8 = v3296;

    // 0x18224c043: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3342;

    // 0x18224c056: mov ebx, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x18224c058: or ebx, edi
    *(bytes<0>*)<sym> = t567;

    // 0x18224c060: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t568;
    *(uint8_t*)0x7fff001fed96 = t569;
    *(uint8_t*)0x7fff001fed95 = t570;
    *(uint8_t*)0x7fff001fed94 = t571;
    *(uint8_t*)0x7fff001fed93 = t572;
    *(uint8_t*)0x7fff001fed92 = t573;
    *(uint8_t*)0x7fff001fed91 = t574;
    *(uint64_t*)0x7fff001fed90 = v3357;

    // 0x18224c077: cmp r9, r10
    *(bytes<0>*)<sym> = t575;

    // 0x18224c07e: add r8d, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x18224c084: cmp r9, r10
    *(bytes<0>*)<sym> = t577;

    // 0x18224c087: sbb r8d, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x18224c08a: add r8d, edi
    *(bytes<0>*)<sym> = t579;

    // 0x18224c0a0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x51c0f8c14ab22236;

    // 0x18224c0a3: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x18224c160: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3704;

    // 0x18224c1a7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v3513;

    // 0x18224c1af: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t580;
    *(uint8_t*)0x7fff001fedce = t581;
    *(uint8_t*)0x7fff001fedcd = t582;
    *(uint8_t*)0x7fff001fedcc = t583;
    *(uint8_t*)0x7fff001fedcb = t584;
    *(uint8_t*)0x7fff001fedca = t585;
    *(uint8_t*)0x7fff001fedc9 = t586;
    *(uint64_t*)0x7fff001fedc8 = v3798;

    // 0x18224c1ba: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t587;
    *(uint8_t*)0x7fff001fedb6 = t588;
    *(uint8_t*)0x7fff001fedb5 = t589;
    *(uint8_t*)0x7fff001fedb4 = t590;
    *(uint8_t*)0x7fff001fedb3 = t591;
    *(uint8_t*)0x7fff001fedb2 = t592;
    *(uint8_t*)0x7fff001fedb1 = t593;
    *(uint64_t*)0x7fff001fedb0 = v3811;

    // 0x18224c1c5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xbd;
    *(uint64_t*)0x7fff001feda0 = v3824;

    // 0x18224c1d4: mov qword ptr [rsi + rcx], rdx
    *(uint64_t*)0x7fff001fedf8 = v3839;

    // 0x18224c1ef: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf5af3b7c52181f99;

    // 0x18224c203: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3893;

    // 0x18224c256: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4001;

    // 0x18224c268: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeb8fa13bd4ecf5c4;

    // 0x18224c29b: mov qword ptr [r9 + rcx], r8
    *(uint8_t*)0x7fff001fedff = t594;
    *(uint8_t*)0x7fff001fedfe = t595;
    *(uint8_t*)0x7fff001fedfd = t596;
    *(uint8_t*)0x7fff001fedfc = t597;
    *(uint8_t*)0x7fff001fedfb = t598;
    *(uint8_t*)0x7fff001fedfa = t599;
    *(uint8_t*)0x7fff001fedf9 = t600;
    *(uint64_t*)0x7fff001fedf8 = v3476;

    // 0x18224c33f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4263;

    // 0x18224c35b: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4100;

    // 0x18224c390: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x27d65e7cf48db816;

    // 0x18224c3c5: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4428;

    // 0x18224c417: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4536;

    // 0x18224c4b7: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4723;

    // 0x18224c504: cmp r13, rcx
    *(bytes<0>*)<sym> = t601;

    // 0x18224c5ef: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t602;
    *(uint8_t*)0x7fff001fee46 = t603;
    *(uint8_t*)0x7fff001fee45 = t604;
    *(uint8_t*)0x7fff001fee44 = t605;
    *(uint8_t*)0x7fff001fee43 = t606;
    *(uint8_t*)0x7fff001fee42 = t607;
    *(uint8_t*)0x7fff001fee41 = t608;
    *(uint64_t*)0x7fff001fee40 = v4988;

    // 0x18224c5f2: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t609;
    *(uint8_t*)0x7fff001fee76 = t610;
    *(uint8_t*)0x7fff001fee75 = t611;
    *(uint8_t*)0x7fff001fee74 = t612;
    *(uint8_t*)0x7fff001fee73 = t613;
    *(uint8_t*)0x7fff001fee72 = t614;
    *(uint8_t*)0x7fff001fee71 = t615;
    *(uint64_t*)0x7fff001fee70 = v5114;

    // 0x18224c62b: mov qword ptr [r15 + 0x68], r8
    *(uint8_t*)0x7fff001feeaf = t616;
    *(uint8_t*)0x7fff001feeae = t617;
    *(uint8_t*)0x7fff001feead = t618;
    *(uint8_t*)0x7fff001feeac = t619;
    *(uint8_t*)0x7fff001feeab = t620;
    *(uint8_t*)0x7fff001feeaa = t621;
    *(uint8_t*)0x7fff001feea9 = t622;
    *(uint64_t*)0x7fff001feea8 = v5189;

    // 0x18224c655: mov qword ptr [r15 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = t623;
    *(uint8_t*)0x7fff001fefa6 = t624;
    *(uint8_t*)0x7fff001fefa5 = t625;
    *(uint8_t*)0x7fff001fefa4 = t626;
    *(uint8_t*)0x7fff001fefa3 = t627;
    *(uint8_t*)0x7fff001fefa2 = t628;
    *(uint8_t*)0x7fff001fefa1 = t629;
    *(uint64_t*)0x7fff001fefa0 = v5052;

    // 0x18224c66a: mov qword ptr [r15 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = t630;
    *(uint8_t*)0x7fff001fefae = t631;
    *(uint8_t*)0x7fff001fefad = t632;
    *(uint8_t*)0x7fff001fefac = t633;
    *(uint8_t*)0x7fff001fefab = t634;
    *(uint8_t*)0x7fff001fefaa = t635;
    *(uint8_t*)0x7fff001fefa9 = t636;
    *(uint64_t*)0x7fff001fefa8 = v5275;

    // 0x18224c671: mov qword ptr [r15 + 0x188], r12
    *(uint8_t*)0x7fff001fefcf = t637;
    *(uint8_t*)0x7fff001fefce = t638;
    *(uint8_t*)0x7fff001fefcd = t639;
    *(uint8_t*)0x7fff001fefcc = t640;
    *(uint8_t*)0x7fff001fefcb = t641;
    *(uint8_t*)0x7fff001fefca = t642;
    *(uint8_t*)0x7fff001fefc9 = t643;
    *(uint64_t*)0x7fff001fefc8 = v5074;

    // 0x18224c6d0: mov qword ptr [r15 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v5386;

    // 0x18224c6fa: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t644;
    *(uint8_t*)0x7fff001fefe6 = t645;
    *(uint8_t*)0x7fff001fefe5 = t646;
    *(uint8_t*)0x7fff001fefe4 = t647;
    *(uint8_t*)0x7fff001fefe3 = t648;
    *(uint8_t*)0x7fff001fefe2 = t649;
    *(uint8_t*)0x7fff001fefe1 = t650;
    *(uint64_t*)0x7fff001fefe0 = v5437;

    // 0x18221a1c6: test rax, rax
    *(bytes<0>*)<sym> = v5574;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x7f;
    *(uint8_t*)0x7fff001ff00a = 0xff;
    *(uint8_t*)0x7fff001ff009 = 0xbd;
    *(uint128_t*)0x7fff001ff008 = 0x38000000017fffbd3d;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t651;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v5295;
    *(uint8_t*)0x7fff001ff006 = v5296;
    *(uint8_t*)0x7fff001ff005 = v5297;
    *(uint8_t*)0x7fff001ff004 = v5298;
    *(uint8_t*)0x7fff001ff003 = v5299;
    *(uint8_t*)0x7fff001ff002 = v5300;
    *(uint8_t*)0x7fff001ff001 = v5301;
    *(uint8_t*)0x7fff001fefff = v2588;
    *(uint8_t*)0x7fff001feffe = v2589;
    *(uint8_t*)0x7fff001feffd = v2590;
    *(uint8_t*)0x7fff001feffc = v2591;
    *(uint8_t*)0x7fff001feffb = v2592;
    *(uint8_t*)0x7fff001feffa = v2593;
    *(uint8_t*)0x7fff001feff9 = v2594;
    *(uint128_t*)0x7fff001feff8 = v5630;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t652;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v5284;
    *(uint8_t*)0x7fff001fefe6 = v5285;
    *(uint8_t*)0x7fff001fefe5 = v5286;
    *(uint8_t*)0x7fff001fefe4 = v5287;
    *(uint8_t*)0x7fff001fefe3 = v5288;
    *(uint8_t*)0x7fff001fefe2 = v5289;
    *(uint8_t*)0x7fff001fefe1 = v5290;
    *(uint8_t*)0x7fff001fefdf = v5251;
    *(uint8_t*)0x7fff001fefde = v5252;
    *(uint8_t*)0x7fff001fefdd = v5253;
    *(uint8_t*)0x7fff001fefdc = v5254;
    *(uint8_t*)0x7fff001fefdb = v5255;
    *(uint8_t*)0x7fff001fefda = v5256;
    *(uint8_t*)0x7fff001fefd9 = v5257;
    *(uint128_t*)0x7fff001fefd8 = v5691;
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
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x7fff001ff0000000000000000000;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t653;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2462;
    *(uint8_t*)0x7fff001fefb6 = v2463;
    *(uint8_t*)0x7fff001fefb5 = v2464;
    *(uint8_t*)0x7fff001fefb4 = v2465;
    *(uint8_t*)0x7fff001fefb3 = v2466;
    *(uint8_t*)0x7fff001fefb2 = v2467;
    *(uint8_t*)0x7fff001fefb1 = v2468;
    *(uint8_t*)0x7fff001fefaf = v2443;
    *(uint8_t*)0x7fff001fefae = v2444;
    *(uint8_t*)0x7fff001fefad = v2445;
    *(uint8_t*)0x7fff001fefac = v2446;
    *(uint8_t*)0x7fff001fefab = v2447;
    *(uint8_t*)0x7fff001fefaa = v2448;
    *(uint8_t*)0x7fff001fefa9 = v2449;
    *(uint128_t*)0x7fff001fefa8 = v5782;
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

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t654;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2413;
    *(uint8_t*)0x7fff001fef96 = v2414;
    *(uint8_t*)0x7fff001fef95 = v2415;
    *(uint8_t*)0x7fff001fef94 = v2416;
    *(uint8_t*)0x7fff001fef93 = v2417;
    *(uint8_t*)0x7fff001fef92 = v2418;
    *(uint8_t*)0x7fff001fef91 = v2419;
    *(uint8_t*)0x7fff001fef8f = v2402;
    *(uint8_t*)0x7fff001fef8e = v2403;
    *(uint8_t*)0x7fff001fef8d = v2404;
    *(uint8_t*)0x7fff001fef8c = v2405;
    *(uint8_t*)0x7fff001fef8b = v2406;
    *(uint8_t*)0x7fff001fef8a = v2407;
    *(uint8_t*)0x7fff001fef89 = v2408;
    *(uint128_t*)0x7fff001fef88 = v5843;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t655;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2334;
    *(uint8_t*)0x7fff001fef56 = v2335;
    *(uint8_t*)0x7fff001fef55 = v2336;
    *(uint8_t*)0x7fff001fef54 = v2337;
    *(uint8_t*)0x7fff001fef53 = v2338;
    *(uint8_t*)0x7fff001fef52 = v2339;
    *(uint8_t*)0x7fff001fef51 = v2340;
    *(uint8_t*)0x7fff001fef4f = v2315;
    *(uint8_t*)0x7fff001fef4e = v2316;
    *(uint8_t*)0x7fff001fef4d = v2317;
    *(uint8_t*)0x7fff001fef4c = v2318;
    *(uint8_t*)0x7fff001fef4b = v2319;
    *(uint8_t*)0x7fff001fef4a = v2320;
    *(uint8_t*)0x7fff001fef49 = v2321;
    *(uint128_t*)0x7fff001fef48 = v5964;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;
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
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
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

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t656;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v5198;
    *(uint8_t*)0x7fff001feee6 = v5199;
    *(uint8_t*)0x7fff001feee5 = v5200;
    *(uint8_t*)0x7fff001feee4 = v5201;
    *(uint8_t*)0x7fff001feee3 = v5202;
    *(uint8_t*)0x7fff001feee2 = v5203;
    *(uint8_t*)0x7fff001feee1 = v5204;
    *(uint8_t*)0x7fff001feedf = v2179;
    *(uint8_t*)0x7fff001feede = v2180;
    *(uint8_t*)0x7fff001feedd = v2181;
    *(uint8_t*)0x7fff001feedc = v2182;
    *(uint8_t*)0x7fff001feedb = v2183;
    *(uint8_t*)0x7fff001feeda = v2184;
    *(uint8_t*)0x7fff001feed9 = v2185;
    *(uint128_t*)0x7fff001feed8 = v6175;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t657;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2187;
    *(uint8_t*)0x7fff001feed6 = v2188;
    *(uint8_t*)0x7fff001feed5 = v2189;
    *(uint8_t*)0x7fff001feed4 = v2190;
    *(uint8_t*)0x7fff001feed3 = v2191;
    *(uint8_t*)0x7fff001feed2 = v2192;
    *(uint8_t*)0x7fff001feed1 = v2193;
    *(uint8_t*)0x7fff001feecf = v2168;
    *(uint8_t*)0x7fff001feece = v2169;
    *(uint8_t*)0x7fff001feecd = v2170;
    *(uint8_t*)0x7fff001feecc = v2171;
    *(uint8_t*)0x7fff001feecb = v2172;
    *(uint8_t*)0x7fff001feeca = v2173;
    *(uint8_t*)0x7fff001feec9 = v2174;
    *(uint128_t*)0x7fff001feec8 = v6206;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t658;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2138;
    *(uint8_t*)0x7fff001feeb6 = v2139;
    *(uint8_t*)0x7fff001feeb5 = v2140;
    *(uint8_t*)0x7fff001feeb4 = v2141;
    *(uint8_t*)0x7fff001feeb3 = v2142;
    *(uint8_t*)0x7fff001feeb2 = v2143;
    *(uint8_t*)0x7fff001feeb1 = v2144;
    *(uint8_t*)0x7fff001feeaf = v5136;
    *(uint8_t*)0x7fff001feeae = v5137;
    *(uint8_t*)0x7fff001feead = v5138;
    *(uint8_t*)0x7fff001feeac = v5139;
    *(uint8_t*)0x7fff001feeab = v5140;
    *(uint8_t*)0x7fff001feeaa = v5141;
    *(uint8_t*)0x7fff001feea9 = v5142;
    *(uint128_t*)0x7fff001feea8 = v6267;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t659;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v2116;
    *(uint8_t*)0x7fff001feea6 = v2117;
    *(uint8_t*)0x7fff001feea5 = v2118;
    *(uint8_t*)0x7fff001feea4 = v2119;
    *(uint8_t*)0x7fff001feea3 = v2120;
    *(uint8_t*)0x7fff001feea2 = v2121;
    *(uint8_t*)0x7fff001feea1 = v2122;
    *(uint8_t*)0x7fff001feea0 = v2123;
    *(uint8_t*)0x7fff001fee9f = v2097;
    *(uint8_t*)0x7fff001fee9e = v2098;
    *(uint8_t*)0x7fff001fee9d = v2099;
    *(uint8_t*)0x7fff001fee9c = v2100;
    *(uint8_t*)0x7fff001fee9b = v2101;
    *(uint8_t*)0x7fff001fee9a = v2102;
    *(uint8_t*)0x7fff001fee99 = v2103;
    *(uint128_t*)0x7fff001fee98 = v6298;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint128_t*)0x7fff001fee88 = 0x600000000400;

    // 0x18221a1cf: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t660;

    // 0x18221a1d4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v2075;
    *(uint8_t*)0x7fff001fee86 = v2076;
    *(uint8_t*)0x7fff001fee85 = v2077;
    *(uint8_t*)0x7fff001fee84 = v2078;
    *(uint8_t*)0x7fff001fee83 = v2079;
    *(uint8_t*)0x7fff001fee82 = v2080;
    *(uint8_t*)0x7fff001fee81 = v2081;
    *(uint8_t*)0x7fff001fee7f = v5125;
    *(uint8_t*)0x7fff001fee7e = v5126;
    *(uint8_t*)0x7fff001fee7d = v5127;
    *(uint8_t*)0x7fff001fee7c = v5128;
    *(uint8_t*)0x7fff001fee7b = v5129;
    *(uint8_t*)0x7fff001fee7a = v5130;
    *(uint8_t*)0x7fff001fee79 = v5131;
    *(uint128_t*)0x7fff001fee78 = v6359;

    // 0x18225cda6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t661;
    *(uint8_t*)0x7fff001fee7e = t662;
    *(uint8_t*)0x7fff001fee7d = t663;
    *(uint8_t*)0x7fff001fee7c = t664;
    *(uint8_t*)0x7fff001fee7b = t665;
    *(uint8_t*)0x7fff001fee7a = t666;
    *(uint8_t*)0x7fff001fee79 = t667;
    *(uint64_t*)0x7fff001fee78 = v6414;

    // 0x18225cdb7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t668;
    *(uint8_t*)0x7fff001ff016 = t669;
    *(uint8_t*)0x7fff001ff015 = t670;
    *(uint8_t*)0x7fff001ff014 = t671;
    *(uint8_t*)0x7fff001ff013 = t672;
    *(uint8_t*)0x7fff001ff012 = t673;
    *(uint8_t*)0x7fff001ff011 = t674;
    *(uint64_t*)0x7fff001ff010 = v6435;

    // 0x18224be3e: push rbp
    *(uint8_t*)0x7fff001fee67 = t675;
    *(uint8_t*)0x7fff001fee66 = t676;
    *(uint8_t*)0x7fff001fee65 = t677;
    *(uint8_t*)0x7fff001fee64 = t678;
    *(uint8_t*)0x7fff001fee63 = t679;
    *(uint8_t*)0x7fff001fee62 = t680;
    *(uint8_t*)0x7fff001fee61 = t681;
    *(uint64_t*)0x7fff001fee60 = v5570;

    // 0x18224be68: cmp r14, rcx
    *(bytes<0>*)<sym> = t682;

    // 0x18224be6b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee5f = t683;
    *(uint8_t*)0x7fff001fee5f = t683;

    // 0x18224be7b: cmp r14, rcx
    *(bytes<0>*)<sym> = t684;

    // 0x18224bec3: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee4f = t685;
    *(uint8_t*)0x7fff001fee4e = t686;
    *(uint8_t*)0x7fff001fee4d = t687;
    *(uint8_t*)0x7fff001fee4c = t688;
    *(uint8_t*)0x7fff001fee4b = t689;
    *(uint8_t*)0x7fff001fee4a = t690;
    *(uint8_t*)0x7fff001fee49 = t691;
    *(uint64_t*)0x7fff001fee48 = v6585;

    // 0x18224bf7b: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee37 = t692;
    *(uint8_t*)0x7fff001fee36 = t693;
    *(uint8_t*)0x7fff001fee35 = t694;
    *(uint8_t*)0x7fff001fee34 = t695;
    *(uint8_t*)0x7fff001fee33 = t696;
    *(uint8_t*)0x7fff001fee32 = t697;
    *(uint8_t*)0x7fff001fee31 = t698;
    *(uint64_t*)0x7fff001fee30 = v6717;

    // 0x18224bfae: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6535;

    // 0x18224bff7: cmp r11, rcx
    *(bytes<0>*)<sym> = t699;

    // 0x18224c00a: and edx, ebx
    *(bytes<0>*)<sym> = t700;

    // 0x18224c010: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee3f = t701;
    *(uint8_t*)0x7fff001fee3e = t702;
    *(uint8_t*)0x7fff001fee3d = t703;
    *(uint8_t*)0x7fff001fee3c = t704;
    *(uint8_t*)0x7fff001fee3b = t705;
    *(uint8_t*)0x7fff001fee3a = t706;
    *(uint8_t*)0x7fff001fee39 = t707;
    *(uint64_t*)0x7fff001fee38 = v6983;

    // 0x18224c01b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001feddf = t708;
    *(uint8_t*)0x7fff001fedde = t709;
    *(uint8_t*)0x7fff001feddd = t710;
    *(uint8_t*)0x7fff001feddc = t711;
    *(uint8_t*)0x7fff001feddb = t712;
    *(uint8_t*)0x7fff001fedda = t713;
    *(uint8_t*)0x7fff001fedd9 = t714;
    *(uint64_t*)0x7fff001fedd8 = v7000;

    // 0x18224c043: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t715;
    *(uint8_t*)0x7fff001fee56 = t716;
    *(uint8_t*)0x7fff001fee55 = t717;
    *(uint8_t*)0x7fff001fee54 = t718;
    *(uint8_t*)0x7fff001fee53 = t719;
    *(uint8_t*)0x7fff001fee52 = t720;
    *(uint8_t*)0x7fff001fee51 = t721;
    *(uint64_t*)0x7fff001fee50 = v7046;

    // 0x18224c056: mov ebx, ecx
    *(bytes<0>*)<sym> = t722;

    // 0x18224c058: or ebx, edi
    *(bytes<0>*)<sym> = t723;

    // 0x18224c060: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fedc7 = t724;
    *(uint8_t*)0x7fff001fedc6 = t725;
    *(uint8_t*)0x7fff001fedc5 = t726;
    *(uint8_t*)0x7fff001fedc4 = t727;
    *(uint8_t*)0x7fff001fedc3 = t728;
    *(uint8_t*)0x7fff001fedc2 = t729;
    *(uint8_t*)0x7fff001fedc1 = t730;
    *(uint64_t*)0x7fff001fedc0 = v7061;

    // 0x18224c077: cmp r9, r10
    *(bytes<0>*)<sym> = t731;

    // 0x18224c07e: add r8d, ecx
    *(bytes<0>*)<sym> = t732;

    // 0x18224c084: cmp r9, r10
    *(bytes<0>*)<sym> = t733;

    // 0x18224c087: sbb r8d, ebx
    *(bytes<0>*)<sym> = t734;

    // 0x18224c08a: add r8d, edi
    *(bytes<0>*)<sym> = t735;

    // 0x18224c0a0: cmp r14, rcx
    *(bytes<0>*)<sym> = t736;

    // 0x18224c0a3: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee47 = t737;
    *(uint8_t*)0x7fff001fee46 = t738;
    *(uint8_t*)0x7fff001fee45 = t739;
    *(uint8_t*)0x7fff001fee44 = t740;
    *(uint8_t*)0x7fff001fee43 = t741;
    *(uint8_t*)0x7fff001fee42 = t742;
    *(uint8_t*)0x7fff001fee41 = t743;
    *(uint64_t*)0x7fff001fee40 = v6500;

    // 0x18224c15a: mov r11d, r14d
    *(bytes<0>*)<sym> = t744;

    // 0x18224c15d: and r11d, edi
    *(bytes<0>*)<sym> = t745;

    // 0x18224c160: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fedcf = t746;
    *(uint8_t*)0x7fff001fedce = t747;
    *(uint8_t*)0x7fff001fedcd = t748;
    *(uint8_t*)0x7fff001fedcc = t749;
    *(uint8_t*)0x7fff001fedcb = t750;
    *(uint8_t*)0x7fff001fedca = t751;
    *(uint8_t*)0x7fff001fedc9 = t752;
    *(uint64_t*)0x7fff001fedc8 = v7410;

    // 0x18224c1a7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v7217;

    // 0x18224c1af: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedff = t753;
    *(uint8_t*)0x7fff001fedfe = t754;
    *(uint8_t*)0x7fff001fedfd = t755;
    *(uint8_t*)0x7fff001fedfc = t756;
    *(uint8_t*)0x7fff001fedfb = t757;
    *(uint8_t*)0x7fff001fedfa = t758;
    *(uint8_t*)0x7fff001fedf9 = t759;
    *(uint64_t*)0x7fff001fedf8 = v7504;

    // 0x18224c1ba: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fede7 = t760;
    *(uint8_t*)0x7fff001fede6 = t761;
    *(uint8_t*)0x7fff001fede5 = t762;
    *(uint8_t*)0x7fff001fede4 = t763;
    *(uint8_t*)0x7fff001fede3 = t764;
    *(uint8_t*)0x7fff001fede2 = t765;
    *(uint8_t*)0x7fff001fede1 = t766;
    *(uint64_t*)0x7fff001fede0 = v7517;

    // 0x18224c1c5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xbd;
    *(uint64_t*)0x7fff001fedd0 = v7530;

    // 0x18224c1d4: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fee2f = t767;
    *(uint8_t*)0x7fff001fee2e = t768;
    *(uint8_t*)0x7fff001fee2d = t769;
    *(uint8_t*)0x7fff001fee2c = t770;
    *(uint8_t*)0x7fff001fee2b = t771;
    *(uint8_t*)0x7fff001fee2a = t772;
    *(uint8_t*)0x7fff001fee29 = t773;
    *(uint64_t*)0x7fff001fee28 = v7545;

    // 0x18224c1ef: cmp r15, rcx
    *(bytes<0>*)<sym> = t774;

    // 0x18224c1fa: movzx ecx, dil
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x18224c1fe: and edx, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x18224c203: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee4f = t778;
    *(uint8_t*)0x7fff001fee4e = t779;
    *(uint8_t*)0x7fff001fee4d = t780;
    *(uint8_t*)0x7fff001fee4c = t781;
    *(uint8_t*)0x7fff001fee4b = t782;
    *(uint8_t*)0x7fff001fee4a = t783;
    *(uint8_t*)0x7fff001fee49 = t784;
    *(uint64_t*)0x7fff001fee48 = v7602;

    // 0x18224c256: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fee17 = t785;
    *(uint8_t*)0x7fff001fee16 = t786;
    *(uint8_t*)0x7fff001fee15 = t787;
    *(uint8_t*)0x7fff001fee14 = t788;
    *(uint8_t*)0x7fff001fee13 = t789;
    *(uint8_t*)0x7fff001fee12 = t790;
    *(uint8_t*)0x7fff001fee11 = t791;
    *(uint64_t*)0x7fff001fee10 = v7710;

    // 0x18224c268: cmp r14, rcx
    *(bytes<0>*)<sym> = t792;

    // 0x18224c29b: mov qword ptr [r9 + rcx], r8
    *(uint8_t*)0x7fff001fee2f = t793;
    *(uint8_t*)0x7fff001fee2e = t794;
    *(uint8_t*)0x7fff001fee2d = t795;
    *(uint8_t*)0x7fff001fee2c = t796;
    *(uint8_t*)0x7fff001fee2b = t797;
    *(uint8_t*)0x7fff001fee2a = t798;
    *(uint8_t*)0x7fff001fee29 = t799;
    *(uint64_t*)0x7fff001fee28 = v7180;

    // 0x18224c321: mov edi, r14d
    *(bytes<0>*)<sym> = t800;

    // 0x18224c33b: movzx edi, dil
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x18224c33f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee57 = t803;
    *(uint8_t*)0x7fff001fee56 = t804;
    *(uint8_t*)0x7fff001fee55 = t805;
    *(uint8_t*)0x7fff001fee54 = t806;
    *(uint8_t*)0x7fff001fee53 = t807;
    *(uint8_t*)0x7fff001fee52 = t808;
    *(uint8_t*)0x7fff001fee51 = t809;
    *(uint64_t*)0x7fff001fee50 = v7975;

    // 0x18224c35b: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fee1f = t810;
    *(uint8_t*)0x7fff001fee1e = t811;
    *(uint8_t*)0x7fff001fee1d = t812;
    *(uint8_t*)0x7fff001fee1c = t813;
    *(uint8_t*)0x7fff001fee1b = t814;
    *(uint8_t*)0x7fff001fee1a = t815;
    *(uint8_t*)0x7fff001fee19 = t816;
    *(uint64_t*)0x7fff001fee18 = v7809;

    // 0x18224c390: cmp r13, rcx
    *(bytes<0>*)<sym> = t817;

    // 0x18224c3be: movzx ecx, sil
    *(bytes<0>*)<sym> = t818;
    *(bytes<0>*)<sym> = t819;

    // 0x18224c3c2: and r8d, ecx
    *(bytes<0>*)<sym> = t820;

    // 0x18224c3c5: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fee07 = t821;
    *(uint8_t*)0x7fff001fee06 = t822;
    *(uint8_t*)0x7fff001fee05 = t823;
    *(uint8_t*)0x7fff001fee04 = t824;
    *(uint8_t*)0x7fff001fee03 = t825;
    *(uint8_t*)0x7fff001fee02 = t826;
    *(uint8_t*)0x7fff001fee01 = t827;
    *(uint64_t*)0x7fff001fee00 = v8143;

    // 0x18224c417: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fee27 = t828;
    *(uint8_t*)0x7fff001fee26 = t829;
    *(uint8_t*)0x7fff001fee25 = t830;
    *(uint8_t*)0x7fff001fee24 = t831;
    *(uint8_t*)0x7fff001fee23 = t832;
    *(uint8_t*)0x7fff001fee22 = t833;
    *(uint8_t*)0x7fff001fee21 = t834;
    *(uint64_t*)0x7fff001fee20 = v8251;

    // 0x18224c4ae: mov ecx, r10d
    *(bytes<0>*)<sym> = t835;

    // 0x18224c4b4: movzx ecx, cl
    *(bytes<0>*)<sym> = t836;
    *(bytes<0>*)<sym> = t837;

    // 0x18224c4b7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = t838;
    *(uint8_t*)0x7fff001fee0e = t839;
    *(uint8_t*)0x7fff001fee0d = t840;
    *(uint8_t*)0x7fff001fee0c = t841;
    *(uint8_t*)0x7fff001fee0b = t842;
    *(uint8_t*)0x7fff001fee0a = t843;
    *(uint8_t*)0x7fff001fee09 = t844;
    *(uint64_t*)0x7fff001fee08 = v8441;

    // 0x18224c504: cmp r13, rcx
    *(bytes<0>*)<sym> = t845;

    // 0x18224c52d: movzx ecx, bl
    *(bytes<0>*)<sym> = t846;
    *(bytes<0>*)<sym> = t847;

    // 0x18224c530: and r10d, ecx
    *(bytes<0>*)<sym> = t848;

    // 0x18224c583: mov edx, r9d
    *(bytes<0>*)<sym> = t849;

    // 0x18224c598: movzx edx, dl
    *(bytes<0>*)<sym> = t850;
    *(bytes<0>*)<sym> = t851;

    // 0x18224c59b: and edx, 1
    *(bytes<0>*)<sym> = t852;

    // 0x18224c5ef: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee7f = t853;
    *(uint8_t*)0x7fff001fee7e = t854;
    *(uint8_t*)0x7fff001fee7d = t855;
    *(uint8_t*)0x7fff001fee7c = t856;
    *(uint8_t*)0x7fff001fee7b = t857;
    *(uint8_t*)0x7fff001fee7a = t858;
    *(uint8_t*)0x7fff001fee79 = t859;
    *(uint64_t*)0x7fff001fee78 = v8709;

    // 0x18224c5f2: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001feeaf = t860;
    *(uint8_t*)0x7fff001feeae = t861;
    *(uint8_t*)0x7fff001feead = t862;
    *(uint8_t*)0x7fff001feeac = t863;
    *(uint8_t*)0x7fff001feeab = t864;
    *(uint8_t*)0x7fff001feeaa = t865;
    *(uint8_t*)0x7fff001feea9 = t866;
    *(uint64_t*)0x7fff001feea8 = v8839;

    // 0x18224c62b: mov qword ptr [r15 + 0x68], r8
    *(uint8_t*)0x7fff001feee7 = t867;
    *(uint8_t*)0x7fff001feee6 = t868;
    *(uint8_t*)0x7fff001feee5 = t869;
    *(uint8_t*)0x7fff001feee4 = t870;
    *(uint8_t*)0x7fff001feee3 = t871;
    *(uint8_t*)0x7fff001feee2 = t872;
    *(uint8_t*)0x7fff001feee1 = t873;
    *(uint64_t*)0x7fff001feee0 = v8914;

    // 0x18224c655: mov qword ptr [r15 + 0x160], rsi
    *(uint8_t*)0x7fff001fefdf = t874;
    *(uint8_t*)0x7fff001fefde = t875;
    *(uint8_t*)0x7fff001fefdd = t876;
    *(uint8_t*)0x7fff001fefdc = t877;
    *(uint8_t*)0x7fff001fefdb = t878;
    *(uint8_t*)0x7fff001fefda = t879;
    *(uint8_t*)0x7fff001fefd9 = t880;
    *(uint64_t*)0x7fff001fefd8 = v8777;

    // 0x18224c66a: mov qword ptr [r15 + 0x168], rsi
    *(uint8_t*)0x7fff001fefe7 = t881;
    *(uint8_t*)0x7fff001fefe6 = t882;
    *(uint8_t*)0x7fff001fefe5 = t883;
    *(uint8_t*)0x7fff001fefe4 = t884;
    *(uint8_t*)0x7fff001fefe3 = t885;
    *(uint8_t*)0x7fff001fefe2 = t886;
    *(uint8_t*)0x7fff001fefe1 = t887;
    *(uint64_t*)0x7fff001fefe0 = v9000;

    // 0x18224c671: mov qword ptr [r15 + 0x188], r12
    *(uint8_t*)0x7fff001ff007 = t888;
    *(uint8_t*)0x7fff001ff006 = t889;
    *(uint8_t*)0x7fff001ff005 = t890;
    *(uint8_t*)0x7fff001ff004 = t891;
    *(uint8_t*)0x7fff001ff003 = t892;
    *(uint8_t*)0x7fff001ff002 = t893;
    *(uint8_t*)0x7fff001ff001 = t894;
    *(uint64_t*)0x7fff001ff000 = v8799;

    // 0x18224c6d0: mov qword ptr [r15 + 0x198], r9
    *(uint8_t*)0x7fff001ff017 = t895;
    *(uint8_t*)0x7fff001ff016 = t896;
    *(uint8_t*)0x7fff001ff015 = t897;
    *(uint8_t*)0x7fff001ff014 = t898;
    *(uint8_t*)0x7fff001ff013 = t899;
    *(uint8_t*)0x7fff001ff012 = t900;
    *(uint8_t*)0x7fff001ff011 = t901;
    *(uint64_t*)0x7fff001ff010 = v9111;

    // 0x18224c6fa: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff01f = t902;
    *(uint8_t*)0x7fff001ff01e = t903;
    *(uint8_t*)0x7fff001ff01d = t904;
    *(uint8_t*)0x7fff001ff01c = t905;
    *(uint8_t*)0x7fff001ff01b = t906;
    *(uint8_t*)0x7fff001ff01a = t907;
    *(uint8_t*)0x7fff001ff019 = t908;
    *(uint64_t*)0x7fff001ff018 = v9162;

    // 0x18221f147: call 0x18221a20d
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x82;
    *(uint8_t*)0x7fff001fee72 = 0x21;
    *(uint8_t*)0x7fff001fee71 = 0xf1;
    *(uint64_t*)0x7fff001fee70 = 0x18221f14c;
```
