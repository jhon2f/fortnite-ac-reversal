# Devirtualized pseudocode — chain driver_140488d8d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140488d8d` |
| seed | `0xa8ac8a3735aae3ac` |
| insns_emulated | `4000` |
| expected_insns | `1321` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a3a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1284 |
| raw mem_writes | 6490 |
| stmts after lifting | 2697 |
| constant-only writes before fold | 1309 |
| constant-only writes after fold  | 1309 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 687 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a3c
```

## CSE common sub-expressions

```
    t1 = (v2796 ^ v2794)
    t2 = (v2800 * v2794)
    t3 = (v2811 >> 0x3c)
    t4 = (v2820 >> 0x20)
    t5 = (v2822 >> (zext<64>(extract<7:0>(v2813)) & 0x3f))
    t6 = (v2829 ^ v2807)
    t7 = (v2838 * v2794)
    t8 = (v2851 ^ v2849)
    t9 = (v2855 * v2849)
   t10 = (v2866 >> 0x3c)
   t11 = (v2875 >> 0x20)
   t12 = (v2877 >> (zext<64>(extract<7:0>(v2868)) & 0x3f))
   t13 = (v2884 ^ v2862)
   t14 = (v2891 * v2849)
   t15 = (v2898 ^ v2845)
   t16 = (v2911 ^ v2902)
   t17 = (v2922 ^ v2920)
   t18 = (v2924 * v2920)
   t19 = (v2935 >> 0x3c)
   t20 = (v2944 >> 0x20)
   t21 = (v2946 >> (zext<64>(extract<7:0>(v2937)) & 0x3f))
   t22 = (v2962 ^ v2960)
   t23 = (v2966 * v2960)
   t24 = (v2977 >> 0x3c)
   t25 = (v2986 >> 0x20)
   t26 = (v2988 >> (zext<64>(extract<7:0>(v2979)) & 0x3f))
   t27 = (v2953 ^ v2931)
   t28 = (v3002 * v2920)
   t29 = (v2995 ^ v2973)
   t30 = (v3013 * v2960)
   t31 = (v3020 ^ v3009)
   t32 = (v3033 ^ v3024)
   t33 = (v3044 ^ v3042)
   t34 = (v3059 * v3042)
   t35 = (v3070 >> 0x3c)
   t36 = (v3079 >> 0x20)
   t37 = (v3081 >> (zext<64>(extract<7:0>(v3072)) & 0x3f))
   t38 = (v3088 ^ v3066)
   t39 = (v3095 * v3042)
   t40 = (v3102 ^ v3031)
   t41 = (v3126 ^ v3106)
   t42 = (v3148 ^ v3135)
   t43 = (v3150 * v3135)
   t44 = (v3161 >> 0x3c)
   t45 = (v3170 >> 0x20)
   t46 = (v3172 >> (zext<64>(extract<7:0>(v3163)) & 0x3f))
   t47 = (v3179 ^ v3157)
   t48 = (v3186 * v3135)
   t49 = (v3193 ^ v2909)
   t50 = (v3046 ^ v3215)
   t51 = (v3217 * v3215)
   t52 = (v3228 >> 0x3c)
   t53 = (v3237 >> 0x20)
   t54 = (v3239 >> (zext<64>(extract<7:0>(v3230)) & 0x3f))
   t55 = (v3246 ^ v3197)
   t56 = (v3248 ^ v3224)
   t57 = (v3262 * v3215)
   t58 = (v3269 ^ v3113)
   t59 = (v3282 ^ v3280)
   t60 = (v3284 * v3280)
   t61 = (v3295 >> 0x3c)
   t62 = (v3304 >> 0x20)
   t63 = (v3306 >> (zext<64>(extract<7:0>(v3297)) & 0x3f))
   t64 = (v3320 ^ v3273)
   t65 = (v3313 ^ v3291)
   t66 = (v3329 * v3280)
   t67 = (v3338 ^ v2909)
   t68 = concat(0x0, ((v3408 == 1) ? 0x1 : 0x0))
   t69 = (v3128 | v3035)
   t70 = (v3322 | v2913)
   t71 = (v3419 | v3412)
   t72 = (v3426 | v3255)
   t73 = concat(0x0, ((v3445 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v3449)
   t75 = (v3468 * v3450)
   t76 = (v3557 - v3470)
   t77 = (v3584 + v3470)
   t78 = (v3592 + v3600)
   t79 = zext<?>(v3616)
   t80 = zext<?>(v3619)
   t81 = zext<?>(v3627)
   t82 = zext<?>(v3630)
   t83 = zext<?>(v3638)
   t84 = zext<?>(v3647)
   t85 = zext<?>(v3650)
   t86 = zext<?>(v3658)
   t87 = zext<?>(v3667)
   t88 = zext<?>(v3676)
   t89 = zext<?>(v3685)
   t90 = (v3693 >> 0x1f)
   t91 = zext<?>(v3702)
   t92 = zext<?>(v3705)
   t93 = (v3713 >> 0x1e)
   t94 = zext<?>(v3722)
   t95 = concat(0x0, (((~(v3739) & ~(v3743)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v3755)
   t97 = zext<?>(v3766)
   t98 = zext<?>(v3775)
   t99 = (v3776 << 0x1f)
  t100 = (v3686 | v3786)
  t101 = zext<?>(v3800)
  t102 = zext<?>(v3808)
  t103 = (v3827 >> 0x3e)
  t104 = (v3612 >> 0x3d)
  t105 = concat(extract<63:8>(v3836), (extract<7:0>(v3836) & 0x2))
  t106 = zext<?>(v3850)
  t107 = zext<?>(v3859)
  t108 = concat(extract<63:8>(v3860), ((v3873 == 1) ? 0x1 : 0x0))
  t109 = concat(0x0, ((((~(v3739) & ~(v3743)) == 1) ? 0x1 : 0x0) & ((v3873 == 1) ? 0x1 : 0x0)))
  t110 = concat(extract<63:8>(v3801), (((~(v3886) & ~(v3890)) == 1) ? 0x1 : 0x0))
  t111 = concat(extract<63:8>(v3801), ((((~(v3886) & ~(v3890)) == 1) ? 0x1 : 0x0) | ((((~(v3739) & ~(v3743)) == 1) ? 0x1 : 0x0) & ((v3873 == 1) ? 0x1 : 0x0))))
  t112 = concat(extract<63:8>(v3801), (((((~(v3886) & ~(v3890)) == 1) ? 0x1 : 0x0) | ((((~(v3739) & ~(v3743)) == 1) ? 0x1 : 0x0) & ((v3873 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v3836) & 0x2)))
  t113 = concat(extract<63:8>(v3829), (extract<7:0>(v3829) + zext<?>(v3910)))
  t114 = concat(extract<63:8>(v3801), ~((((((~(v3886) & ~(v3890)) == 1) ? 0x1 : 0x0) | ((((~(v3739) & ~(v3743)) == 1) ? 0x1 : 0x0) & ((v3873 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v3836) & 0x2))))
  t115 = concat(extract<63:8>(v3801), (~((((((~(v3886) & ~(v3890)) == 1) ? 0x1 : 0x0) | ((((~(v3739) & ~(v3743)) == 1) ? 0x1 : 0x0) & ((v3873 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v3836) & 0x2))) + (extract<7:0>(v3829) + zext<?>(v3910))))
  t116 = (v3934 & v3793)
  t117 = zext<?>(v3944)
  t118 = (v3945 << 0x3e)
  t119 = (v3936 | v3947)
  t120 = zext<?>(v4067)
  t121 = (v4118 + v4155)
  t122 = (v4874 * v4876)
  t123 = (v4882 - v4878)
  t124 = (v4890 - v4281)
  t125 = (v4912 + v4920)
  t126 = (v4944 - v4938)
  t127 = (v4952 - v4878)
  t128 = (v4968 + v4878)
  t129 = (v4978 + v4938)
  t130 = (v5053 * v4876)
  t131 = (v5081 - v5075)
  t132 = (v5103 + v5089)
  t133 = (v5119 - v5129)
  t134 = (v5133 - v5075)
  t135 = (v5149 + v5075)
  t136 = (v5157 + v5129)
  t137 = (v5275 ^ v5273)
  t138 = (v5277 * v5273)
  t139 = (v5288 >> 0x3c)
  t140 = (v5297 >> 0x20)
  t141 = (v5299 >> (zext<64>(extract<7:0>(v5290)) & 0x3f))
  t142 = (v5306 ^ v5284)
  t143 = (v5322 ^ v5320)
  t144 = (v5324 * v5320)
  t145 = (v5335 >> 0x3c)
  t146 = (v5344 >> 0x20)
  t147 = (v5346 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
  t148 = (v5313 * v5273)
  t149 = (v5360 ^ v2909)
  t150 = (v5353 ^ v5331)
  t151 = (v5371 * v5320)
  t152 = (v5378 ^ v3031)
  t153 = (v5419 + v5364)
  t154 = (v5631 + v5465)
  t155 = (v5633 * v5079)
  t156 = (v5824 - v5641)
  t157 = (v5834 + v5826)
  t158 = (v6054 - v5848)
  t159 = (v6245 - v5848)
  t160 = (v6252 - v6077)
  t161 = (v6268 + v6260)
  t162 = (v6302 + v5848)
  t163 = (v6323 - v6315)
  t164 = (v6345 - v6337)
  t165 = (v6359 ^ v6355)
  t166 = (v6361 * v6355)
  t167 = (v6372 >> 0x3c)
  t168 = (v6381 >> 0x20)
  t169 = (v6383 >> (zext<64>(extract<7:0>(v6374)) & 0x3f))
  t170 = (v6399 ^ v6397)
  t171 = (v6401 * v6397)
  t172 = (v6412 >> 0x3c)
  t173 = (v6421 >> 0x20)
  t174 = (v6423 >> (zext<64>(extract<7:0>(v6414)) & 0x3f))
  t175 = (v6390 ^ v6368)
  t176 = (v6437 * v6355)
  t177 = (v6430 ^ v6408)
  t178 = (v6448 * v6397)
  t179 = (v6455 ^ v6444)
  t180 = (v6466 ^ v6459)
  t181 = (v6477 ^ v6475)
  t182 = (v6479 * v6475)
  t183 = (v6490 >> 0x3c)
  t184 = (v6499 >> 0x20)
  t185 = (v6501 >> (zext<64>(extract<7:0>(v6492)) & 0x3f))
  t186 = (v6508 ^ v6486)
  t187 = (v6515 * v6475)
  t188 = (v6522 ^ v6444)
  t189 = (v6533 ^ v6526)
  t190 = (v6535 | v6468)
  t191 = concat(0x35e132, ((v6577 == 1) ? 0x1 : 0x0))
  t192 = (v6590 ^ v6588)
  t193 = (v6592 * v6588)
  t194 = (v6603 >> 0x3c)
  t195 = (v6612 >> 0x20)
  t196 = (v6614 >> (zext<64>(extract<7:0>(v6605)) & 0x3f))
  t197 = (v6621 ^ v6599)
  t198 = (v6628 * v6588)
  t199 = (v6635 ^ v6444)
  t200 = concat(0x0, ((v6654 == 1) ? 0x1 : 0x0))
  t201 = (v6673 ^ v6671)
  t202 = (v6677 * v6671)
  t203 = (v6688 >> 0x3c)
  t204 = (v6697 >> 0x20)
  t205 = (v6699 >> (zext<64>(extract<7:0>(v6690)) & 0x3f))
  t206 = (v6706 ^ v6684)
  t207 = (v6713 * v6671)
  t208 = (v6720 ^ v6444)
  t209 = (v6742 - v5848)
  t210 = (v6744 - v6077)
  t211 = (v6784 + v6776)
  t212 = (v5848 + v3974)
  t213 = (v6794 + v6302)
  t214 = (v6826 + v6818)
  t215 = (v6861 * v6863)
  t216 = (v6869 * v6863)
  t217 = (v6887 * v6877)
  t218 = (v6865 - v6893)
  t219 = (v6877 - v6915)
  t220 = -(v6893)
  t221 = (v6871 - v6893)
  t222 = (v6975 + v6995)
  t223 = (v6923 - v6995)
  t224 = (v6985 - v6995)
  t225 = (v7129 - v7121)
  t226 = (v7131 + v7139)
  t227 = (v7151 * v7141)
  t228 = (v7173 - v7121)
  t229 = (v7175 - v7169)
  t230 = (v7183 + v7139)
  t231 = (v7141 - v7169)
  t232 = (v7169 + v7121)
  t233 = (v7199 - v7215)
  t234 = (v7207 + v7215)
  t235 = (v7235 + v7227)
  t236 = (v7908 - v7904)
  t237 = zext<?>(v7965)
  t238 = zext<?>(v7973)
  t239 = (v7986 | v2964)
  t240 = (v8006 - v7988)
  t241 = (v8016 * v8008)
  t242 = zext<?>(v8033)
  t243 = (v8070 >> 0x1e)
  t244 = zext<?>(v8079)
  t245 = zext<?>(v8082)
  t246 = concat(0x0, (((~(v8099) & ~(v8103)) == 1) ? 0x1 : 0x0))
  t247 = concat(0x0, (((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v8124)
  t249 = zext<?>(v8135)
  t250 = zext<?>(v8143)
  t251 = zext<?>(v8152)
  t252 = zext<?>(v8161)
  t253 = (v8153 << 0x1e)
  t254 = (v7963 >> 0x3c)
  t255 = concat(0x0, extract<7:0>(v8183))
  t256 = concat(extract<63:8>(v8183), (((~(v8230) & ~(v8234)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v8255)
  t258 = concat(extract<63:8>(v8256), ((v8269 == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, ((((~(v8099) & ~(v8103)) == 1) ? 0x1 : 0x0) & ((v8269 == 1) ? 0x1 : 0x0)))
  t260 = concat(0x0, (((((~(v8099) & ~(v8103)) == 1) ? 0x1 : 0x0) & ((v8269 == 1) ? 0x1 : 0x0)) | (((~(v8230) & ~(v8234)) == 1) ? 0x1 : 0x0)))
  t261 = concat(0x0, (((~(v8289) & ~(v8293)) == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v8364)
  t263 = zext<?>(v8373)
  t264 = concat(extract<63:8>(v8136), ((v8387 == 1) ? 0x1 : 0x0))
  t265 = concat(0x0, v8198)
  t266 = concat(0x0, (v8198 + (((((~(v8099) & ~(v8103)) == 1) ? 0x1 : 0x0) & ((v8269 == 1) ? 0x1 : 0x0)) | (((~(v8230) & ~(v8234)) == 1) ? 0x1 : 0x0))))
  t267 = concat(0x0, ((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) & ((v8387 == 1) ? 0x1 : 0x0)))
  t268 = concat(0x0, (((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) & ((v8387 == 1) ? 0x1 : 0x0)) | (((~(v8289) & ~(v8293)) == 1) ? 0x1 : 0x0)))
  t269 = concat(0x0, ((((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) & ((v8387 == 1) ? 0x1 : 0x0)) | (((~(v8289) & ~(v8293)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8183)))
  t270 = concat(0x0, ((v8198 + (((((~(v8099) & ~(v8103)) == 1) ? 0x1 : 0x0) & ((v8269 == 1) ? 0x1 : 0x0)) | (((~(v8230) & ~(v8234)) == 1) ? 0x1 : 0x0))) - ((((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) & ((v8387 == 1) ? 0x1 : 0x0)) | (((~(v8289) & ~(v8293)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8183))))
  t271 = (v8176 & v8439)
  t272 = zext<?>(v8449)
  t273 = (v8450 << 0x3c)
  t274 = (v8459 + v8018)
  t275 = (v8441 - v8461)
  t276 = (v8469 + v8452)
  t277 = (v8018 + v8487)
  t278 = (v8008 - v8491)
  t279 = (v8511 * v4015)
  t280 = (v8513 - v8461)
  t281 = (v8525 - v8487)
  t282 = (v8487 + v8461)
  t283 = -(v8590)
  t284 = (v8600 * v8602)
  t285 = (v8590 + v8604)
  t286 = -(v8608)
  t287 = (v8592 - v8656)
  t288 = (v8640 + v8672)
  t289 = (v8664 - v8672)
  t290 = (v8791 - v4081)
  t291 = (v8803 + v8795)
  t292 = (v8819 * v8602)
  t293 = (v8805 * v8602)
  t294 = (v8837 * v8602)
  t295 = (v8843 * v8602)
  t296 = (v8827 * v8849)
  t297 = (v8855 * v8851)
  t298 = (v8861 * v8851)
  t299 = (v8857 + v8849)
  t300 = (v8875 * v8849)
  t301 = (v8881 - v8849)
  t302 = (v8877 + v8863)
  t303 = (v8883 + v8863)
  t304 = (v8956 + v8913)
  t305 = (v8989 - v8829)
  t306 = -(v9009)
  t307 = (v9033 + v9017)
  t308 = (v9058 - v9062)
  t309 = (v9064 - v8833)
  t310 = (v9080 + v9072)
  t311 = (v9062 + v9094)
  t312 = -(v9094)
  t313 = (v9118 + v9102)
  t314 = (v9141 - v9143)
  t315 = (v9153 * v9145)
  t316 = -(v9143)
  t317 = (v9143 + v9155)
  t318 = (v9161 - v9155)
  t319 = (v9145 - v9155)
  t320 = (v9169 + v9193)
  t321 = (v9185 - v9193)
  t322 = (v9238 - v9236)
  t323 = (v9248 + v9240)
  t324 = (v9270 - v9262)
  t325 = (v9286 - v9262)
  t326 = (v9310 - v9262)
  t327 = (v9338 + v9336)
  t328 = (v9262 + v3974)
  t329 = (v9372 + v9364)
  t330 = (v9407 + v8845)
  t331 = (v9429 + v9421)
  t332 = (v9421 - v9439)
  t333 = (v9451 + v9443)
  t334 = (v9473 + v9465)
  t335 = (v9495 + v9487)
  t336 = (v9517 + v9509)
  t337 = (v8839 + v4013)
  t338 = (v9539 + v9439)
  t339 = (v9587 + v9579)
  t340 = (v9589 + v6842)
  t341 = (v9771 * v9769)
  t342 = (v9777 >> 0x20)
  t343 = (v9786 >> 0x3c)
  t344 = (v9779 >> (zext<64>(extract<7:0>(v9788)) & 0x3f))
  t345 = (v9795 ^ v9773)
  t346 = (v9804 * v9769)
  t347 = (v9811 ^ v9765)
  t348 = (v9767 << 0x30)
  t349 = (v9822 | v9661)
  t350 = (v9836 * v9815)
  t351 = -(v9838)
  t352 = (v9854 * v9815)
  t353 = (v9860 ^ v9765)
  t354 = (v9862 ^ v9856)
  t355 = (v9876 * v9815)
  t356 = (v9882 - v9878)
  t357 = extract<63:56>(v2048)
  t358 = extract<55:48>(v2048)
  t359 = extract<47:40>(v2048)
  t360 = extract<39:32>(v2048)
  t361 = extract<31:24>(v2048)
  t362 = extract<23:16>(v2048)
  t363 = extract<15:8>(v2048)
  t364 = extract<63:56>(v2050)
  t365 = extract<55:48>(v2050)
  t366 = extract<47:40>(v2050)
  t367 = extract<39:32>(v2050)
  t368 = extract<31:24>(v2050)
  t369 = extract<23:16>(v2050)
  t370 = extract<15:8>(v2050)
  t371 = extract<63:56>(v2054)
  t372 = extract<55:48>(v2054)
  t373 = extract<47:40>(v2054)
  t374 = extract<39:32>(v2054)
  t375 = extract<31:24>(v2054)
  t376 = extract<23:16>(v2054)
  t377 = extract<15:8>(v2054)
  t378 = extract<63:56>(v2058)
  t379 = extract<55:48>(v2058)
  t380 = extract<47:40>(v2058)
  t381 = extract<39:32>(v2058)
  t382 = extract<31:24>(v2058)
  t383 = extract<23:16>(v2058)
  t384 = extract<15:8>(v2058)
  t385 = extract<63:56>(v2056)
  t386 = extract<55:48>(v2056)
  t387 = extract<47:40>(v2056)
  t388 = extract<39:32>(v2056)
  t389 = extract<31:24>(v2056)
  t390 = extract<23:16>(v2056)
  t391 = extract<15:8>(v2056)
  t392 = extract<63:56>(v2051)
  t393 = extract<55:48>(v2051)
  t394 = extract<47:40>(v2051)
  t395 = extract<39:32>(v2051)
  t396 = extract<31:24>(v2051)
  t397 = extract<23:16>(v2051)
  t398 = extract<15:8>(v2051)
  t399 = extract<63:56>(v2053)
  t400 = extract<55:48>(v2053)
  t401 = extract<47:40>(v2053)
  t402 = extract<39:32>(v2053)
  t403 = extract<31:24>(v2053)
  t404 = extract<23:16>(v2053)
  t405 = extract<15:8>(v2053)
  t406 = extract<63:56>(v2055)
  t407 = extract<55:48>(v2055)
  t408 = extract<47:40>(v2055)
  t409 = extract<39:32>(v2055)
  t410 = extract<31:24>(v2055)
  t411 = extract<23:16>(v2055)
  t412 = extract<15:8>(v2055)
  t413 = extract<63:56>(v2057)
  t414 = extract<55:48>(v2057)
  t415 = extract<47:40>(v2057)
  t416 = extract<39:32>(v2057)
  t417 = extract<31:24>(v2057)
  t418 = extract<23:16>(v2057)
  t419 = extract<15:8>(v2057)
  t420 = extract<63:56>(v2403)
  t421 = extract<55:48>(v2403)
  t422 = extract<47:40>(v2403)
  t423 = extract<39:32>(v2403)
  t424 = extract<31:24>(v2403)
  t425 = extract<23:16>(v2403)
  t426 = extract<15:8>(v2403)
  t427 = extract<63:56>(v2059)
  t428 = extract<55:48>(v2059)
  t429 = extract<47:40>(v2059)
  t430 = extract<39:32>(v2059)
  t431 = extract<31:24>(v2059)
  t432 = extract<23:16>(v2059)
  t433 = extract<15:8>(v2059)
  t434 = extract<63:56>(v2049)
  t435 = extract<55:48>(v2049)
  t436 = extract<47:40>(v2049)
  t437 = extract<39:32>(v2049)
  t438 = extract<31:24>(v2049)
  t439 = extract<23:16>(v2049)
  t440 = extract<15:8>(v2049)
  t441 = extract<63:56>(v2964)
  t442 = extract<55:48>(v2964)
  t443 = extract<47:40>(v2964)
  t444 = extract<39:32>(v2964)
  t445 = extract<31:24>(v2964)
  t446 = extract<23:16>(v2964)
  t447 = extract<15:8>(v2964)
  t448 = extract<63:56>(v3031)
  t449 = extract<55:48>(v3031)
  t450 = extract<47:40>(v3031)
  t451 = extract<39:32>(v3031)
  t452 = extract<31:24>(v3031)
  t453 = extract<23:16>(v3031)
  t454 = extract<15:8>(v3031)
  t455 = extract<63:56>(v2853)
  t456 = extract<55:48>(v2853)
  t457 = extract<47:40>(v2853)
  t458 = extract<39:32>(v2853)
  t459 = extract<31:24>(v2853)
  t460 = extract<23:16>(v2853)
  t461 = extract<15:8>(v2853)
  t462 = extract<63:56>(v2909)
  t463 = extract<55:48>(v2909)
  t464 = extract<47:40>(v2909)
  t465 = extract<39:32>(v2909)
  t466 = extract<31:24>(v2909)
  t467 = extract<23:16>(v2909)
  t468 = extract<15:8>(v2909)
  t469 = (v3384 - v3393)
  t470 = (extract<31:0>(v3410) & extract<31:0>(v3447))
  t471 = extract<63:56>(v3450)
  t472 = extract<55:48>(v3450)
  t473 = extract<47:40>(v3450)
  t474 = extract<39:32>(v3450)
  t475 = extract<31:24>(v3449)
  t476 = extract<23:16>(v3449)
  t477 = extract<15:8>(v3449)
  t478 = extract<31:0>(v3612)
  t479 = (v3616 & 0x7fffffff)
  t480 = (v3627 & 0x183fffbe)
  t481 = (v3630 + v3630)
  t482 = extract<31:0>((0x583fffbe + v3612))
  t483 = (v3647 & 0x7fffffff)
  t484 = -(v3638)
  t485 = (v3658 + extract<31:0>(v3612))
  t486 = (v3667 + 0x583fffbe)
  t487 = (v3676 & 0x7fffffff)
  t488 = extract<31:0>(v3695)
  t489 = (v3702 & 0x7fffffff)
  t490 = (extract<31:0>(v3715) & 0x4a49fa11)
  t491 = (v3685 - v3650)
  t492 = (v3650 - v3619)
  t493 = ((extract<31:0>(v3695) + 0x2524fd08) + zext<?>(v3749))
  t494 = (v3755 - v3722)
  t495 = (v3766 - extract<31:0>(v3745))
  t496 = (v3775 & 0x7fffffff)
  t497 = (v3755 & 0x7fffffff)
  t498 = extract<63:56>(v3612)
  t499 = extract<55:48>(v3612)
  t500 = extract<47:40>(v3612)
  t501 = extract<39:32>(v3612)
  t502 = extract<31:24>(v3612)
  t503 = extract<23:16>(v3612)
  t504 = extract<15:8>(v3612)
  t505 = (v3722 + extract<31:0>(v3745))
  t506 = -(v3850)
  t507 = (v3859 & 0x7fffffff)
  t508 = (v3800 - v3808)
  t509 = (v3808 - v3705)
  t510 = (~((((((~(v3886) & ~(v3890)) == 1) ? 0x1 : 0x0) | ((((~(v3739) & ~(v3743)) == 1) ? 0x1 : 0x0) & ((v3873 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v3836) & 0x2))) + (extract<7:0>(v3829) + zext<?>(v3910)))
  t511 = zext<?>(v3943)
  t512 = extract<63:56>(v3954)
  t513 = extract<55:48>(v3954)
  t514 = extract<47:40>(v3954)
  t515 = extract<39:32>(v3954)
  t516 = extract<31:24>(v3954)
  t517 = extract<23:16>(v3954)
  t518 = extract<15:8>(v3954)
  t519 = extract<63:56>(v3987)
  t520 = extract<55:48>(v3987)
  t521 = extract<47:40>(v3987)
  t522 = extract<39:32>(v3987)
  t523 = extract<31:24>(v3987)
  t524 = extract<23:16>(v3987)
  t525 = extract<15:8>(v3987)
  t526 = extract<63:56>(v4000)
  t527 = extract<55:48>(v4000)
  t528 = extract<47:40>(v4000)
  t529 = extract<39:32>(v4000)
  t530 = extract<31:24>(v4000)
  t531 = extract<23:16>(v4000)
  t532 = extract<15:8>(v4000)
  t533 = extract<63:56>(v4015)
  t534 = extract<55:48>(v4015)
  t535 = extract<47:40>(v4015)
  t536 = extract<39:32>(v4015)
  t537 = extract<31:24>(v4015)
  t538 = extract<23:16>(v4015)
  t539 = extract<15:8>(v4015)
  t540 = extract<63:56>(v4041)
  t541 = extract<55:48>(v4041)
  t542 = extract<47:40>(v4041)
  t543 = extract<39:32>(v4041)
  t544 = extract<31:24>(v4041)
  t545 = extract<23:16>(v4041)
  t546 = extract<15:8>(v4041)
  t547 = extract<31:0>(v2403)
  t548 = extract<63:56>(v4068)
  t549 = extract<55:48>(v4068)
  t550 = extract<47:40>(v4068)
  t551 = extract<39:32>(v4068)
  t552 = extract<63:56>(v4081)
  t553 = extract<55:48>(v4081)
  t554 = extract<47:40>(v4081)
  t555 = extract<39:32>(v4081)
  t556 = extract<31:24>(v4081)
  t557 = extract<23:16>(v4081)
  t558 = extract<15:8>(v4081)
  t559 = extract<63:56>(v4094)
  t560 = extract<55:48>(v4094)
  t561 = extract<47:40>(v4094)
  t562 = extract<39:32>(v4094)
  t563 = extract<31:24>(v4094)
  t564 = extract<23:16>(v4094)
  t565 = extract<15:8>(v4094)
  t566 = extract<63:56>(v3961)
  t567 = extract<55:48>(v3961)
  t568 = extract<47:40>(v3961)
  t569 = extract<39:32>(v3961)
  t570 = extract<31:24>(v3961)
  t571 = extract<23:16>(v3961)
  t572 = extract<15:8>(v3961)
  t573 = extract<63:56>(v4174)
  t574 = extract<55:48>(v4174)
  t575 = extract<47:40>(v4174)
  t576 = extract<39:32>(v4174)
  t577 = extract<31:24>(v4174)
  t578 = extract<23:16>(v4174)
  t579 = extract<15:8>(v4174)
  t580 = extract<63:56>(v5177)
  t581 = extract<55:48>(v5177)
  t582 = extract<47:40>(v5177)
  t583 = extract<39:32>(v5177)
  t584 = extract<31:24>(v5177)
  t585 = extract<23:16>(v5177)
  t586 = extract<15:8>(v5177)
  t587 = extract<63:56>(v5465)
  t588 = extract<55:48>(v5465)
  t589 = extract<47:40>(v5465)
  t590 = extract<39:32>(v5465)
  t591 = extract<31:24>(v5465)
  t592 = extract<23:16>(v5465)
  t593 = extract<15:8>(v5465)
  t594 = extract<63:56>(v6302)
  t595 = extract<55:48>(v6302)
  t596 = extract<47:40>(v6302)
  t597 = extract<39:32>(v6302)
  t598 = extract<31:24>(v6302)
  t599 = extract<23:16>(v6302)
  t600 = extract<15:8>(v6302)
  t601 = (v6639 - v6646)
  t602 = extract<63:56>(v6724)
  t603 = extract<55:48>(v6724)
  t604 = extract<47:40>(v6724)
  t605 = extract<39:32>(v6724)
  t606 = extract<31:24>(v6724)
  t607 = extract<23:16>(v6724)
  t608 = extract<15:8>(v6724)
  t609 = extract<63:56>(v6842)
  t610 = extract<55:48>(v6842)
  t611 = extract<47:40>(v6842)
  t612 = extract<39:32>(v6842)
  t613 = extract<31:24>(v6842)
  t614 = extract<23:16>(v6842)
  t615 = extract<15:8>(v6842)
  t616 = extract<63:56>(v7091)
  t617 = extract<55:48>(v7091)
  t618 = extract<47:40>(v7091)
  t619 = extract<39:32>(v7091)
  t620 = extract<31:24>(v7091)
  t621 = extract<23:16>(v7091)
  t622 = extract<15:8>(v7091)
  t623 = extract<63:56>(v7151)
  t624 = extract<55:48>(v7151)
  t625 = extract<47:40>(v7151)
  t626 = extract<39:32>(v7151)
  t627 = extract<63:56>(v7282)
  t628 = extract<55:48>(v7282)
  t629 = extract<47:40>(v7282)
  t630 = extract<39:32>(v7282)
  t631 = extract<31:24>(v7282)
  t632 = extract<23:16>(v7282)
  t633 = extract<15:8>(v7282)
  t634 = extract<31:0>(v7963)
  t635 = extract<63:56>(v7988)
  t636 = extract<55:48>(v7988)
  t637 = extract<47:40>(v7988)
  t638 = extract<39:32>(v7988)
  t639 = extract<31:24>(v7988)
  t640 = extract<23:16>(v7988)
  t641 = extract<15:8>(v7988)
  t642 = (v7973 & 0x3fffffff)
  t643 = extract<31:0>(v8072)
  t644 = -(v8033)
  t645 = (v8079 + extract<31:0>(v8105))
  t646 = (v8124 & 0x3fffffff)
  t647 = (v8124 - v8082)
  t648 = (v8143 - extract<31:0>(v8122))
  t649 = (0x3fffffff & v8152)
  t650 = extract<63:56>(v8183)
  t651 = extract<55:48>(v8183)
  t652 = extract<47:40>(v8183)
  t653 = extract<39:32>(v8183)
  t654 = extract<31:24>(v8183)
  t655 = extract<23:16>(v8183)
  t656 = extract<15:8>(v8183)
  t657 = -(v8135)
  t658 = (extract<31:0>(v8072) + extract<31:0>(v8105))
  t659 = (v8255 & 0x3fffffff)
  t660 = (v8161 - v8135)
  t661 = extract<63:56>(v8297)
  t662 = extract<55:48>(v8297)
  t663 = extract<47:40>(v8297)
  t664 = extract<39:32>(v8297)
  t665 = extract<31:24>(v8297)
  t666 = extract<23:16>(v8297)
  t667 = extract<15:8>(v8297)
  t668 = extract<63:56>(v8310)
  t669 = extract<55:48>(v8310)
  t670 = extract<47:40>(v8310)
  t671 = extract<39:32>(v8310)
  t672 = extract<31:24>(v8310)
  t673 = extract<23:16>(v8310)
  t674 = extract<15:8>(v8310)
  t675 = extract<63:56>(v8323)
  t676 = extract<55:48>(v8323)
  t677 = extract<47:40>(v8323)
  t678 = extract<39:32>(v8323)
  t679 = extract<31:24>(v8323)
  t680 = extract<23:16>(v8323)
  t681 = extract<15:8>(v8323)
  t682 = (v8082 + extract<31:0>(v8122))
  t683 = -(v8364)
  t684 = (v8373 & 0x3fffffff)
  t685 = ((v8198 + (((((~(v8099) & ~(v8103)) == 1) ? 0x1 : 0x0) & ((v8269 == 1) ? 0x1 : 0x0)) | (((~(v8230) & ~(v8234)) == 1) ? 0x1 : 0x0))) - ((((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) & ((v8387 == 1) ? 0x1 : 0x0)) | (((~(v8289) & ~(v8293)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8183)))
  t686 = zext<?>(v8448)
  t687 = extract<63:56>(v8563)
  t688 = extract<55:48>(v8563)
  t689 = extract<47:40>(v8563)
  t690 = extract<39:32>(v8563)
  t691 = extract<31:24>(v8563)
  t692 = extract<23:16>(v8563)
  t693 = extract<15:8>(v8563)
  t694 = extract<63:56>(v8698)
  t695 = extract<55:48>(v8698)
  t696 = extract<47:40>(v8698)
  t697 = extract<39:32>(v8698)
  t698 = extract<31:24>(v8698)
  t699 = extract<23:16>(v8698)
  t700 = extract<15:8>(v8698)
  t701 = extract<63:56>(v8960)
  t702 = extract<55:48>(v8960)
  t703 = extract<47:40>(v8960)
  t704 = extract<39:32>(v8960)
  t705 = extract<31:24>(v8960)
  t706 = extract<23:16>(v8960)
  t707 = extract<15:8>(v8960)
  t708 = extract<63:56>(v9037)
  t709 = extract<55:48>(v9037)
  t710 = extract<47:40>(v9037)
  t711 = extract<39:32>(v9037)
  t712 = extract<31:24>(v9037)
  t713 = extract<23:16>(v9037)
  t714 = extract<15:8>(v9037)
  t715 = extract<63:56>(v9122)
  t716 = extract<55:48>(v9122)
  t717 = extract<47:40>(v9122)
  t718 = extract<39:32>(v9122)
  t719 = extract<31:24>(v9122)
  t720 = extract<23:16>(v9122)
  t721 = extract<15:8>(v9122)
  t722 = extract<63:56>(v9217)
  t723 = extract<55:48>(v9217)
  t724 = extract<47:40>(v9217)
  t725 = extract<39:32>(v9217)
  t726 = extract<31:24>(v9217)
  t727 = extract<23:16>(v9217)
  t728 = extract<15:8>(v9217)
  t729 = extract<63:56>(v9388)
  t730 = extract<55:48>(v9388)
  t731 = extract<47:40>(v9388)
  t732 = extract<39:32>(v9388)
  t733 = extract<31:24>(v9388)
  t734 = extract<23:16>(v9388)
  t735 = extract<15:8>(v9388)
  t736 = extract<63:56>(v9683)
  t737 = extract<55:48>(v9683)
  t738 = extract<47:40>(v9683)
  t739 = extract<39:32>(v9683)
  t740 = extract<31:24>(v9683)
  t741 = extract<23:16>(v9683)
  t742 = extract<15:8>(v9683)
  t743 = extract<63:56>(v9681)
  t744 = extract<55:48>(v9681)
  t745 = extract<47:40>(v9681)
  t746 = extract<39:32>(v9681)
  t747 = extract<31:24>(v9681)
  t748 = extract<23:16>(v9681)
  t749 = extract<15:8>(v9681)
  t750 = extract<7:0>(v9829)
  t751 = (0x2 * extract<7:0>(v9829))
  t752 = (0x3 * extract<7:0>(v9829))
  t753 = (0x4 * extract<7:0>(v9829))
  t754 = (0x5 * extract<7:0>(v9829))
  t755 = (0x6 * extract<7:0>(v9829))
  t756 = (0x7 * extract<7:0>(v9829))
  t757 = (0x8 * extract<7:0>(v9829))
  t758 = (0x9 * extract<7:0>(v9829))
  t759 = (0xa * extract<7:0>(v9829))
  t760 = (0xb * extract<7:0>(v9829))
  t761 = (0xc * extract<7:0>(v9829))
  t762 = (0xd * extract<7:0>(v9829))
  t763 = (0xe * extract<7:0>(v9829))
  t764 = (0xf * extract<7:0>(v9829))
  t765 = (0x10 * extract<7:0>(v9829))
  t766 = (0x11 * extract<7:0>(v9829))
  t767 = (0x12 * extract<7:0>(v9829))
  t768 = (0x13 * extract<7:0>(v9829))
  t769 = (0x14 * extract<7:0>(v9829))
  t770 = (0x15 * extract<7:0>(v9829))
  t771 = (0x16 * extract<7:0>(v9829))
  t772 = (0x17 * extract<7:0>(v9829))
  t773 = (0x18 * extract<7:0>(v9829))
  t774 = (0x19 * extract<7:0>(v9829))
  t775 = (0x1a * extract<7:0>(v9829))
  t776 = (0x1b * extract<7:0>(v9829))
  t777 = (0x1c * extract<7:0>(v9829))
  t778 = (0x1d * extract<7:0>(v9829))
  t779 = (0x1e * extract<7:0>(v9829))
  t780 = (0x1f * extract<7:0>(v9829))
  t781 = (0x20 * extract<7:0>(v9829))
  t782 = (0x21 * extract<7:0>(v9829))
  t783 = (0x22 * extract<7:0>(v9829))
  t784 = (0x23 * extract<7:0>(v9829))
  t785 = (0x24 * extract<7:0>(v9829))
  t786 = (0x25 * extract<7:0>(v9829))
  t787 = (0x26 * extract<7:0>(v9829))
  t788 = (0x27 * extract<7:0>(v9829))
  t789 = (0x28 * extract<7:0>(v9829))
  t790 = (0x29 * extract<7:0>(v9829))
  t791 = (0x2a * extract<7:0>(v9829))
  t792 = (0x2b * extract<7:0>(v9829))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14022784e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14088c325: mov rbp, rsp
    rbp = v2770;

    // 0x14088c32f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14088c341: mov rdx, rcx
    rdx = v2792;

    // 0x14088c344: mov rsi, rcx
    rsi = v2792;

    // 0x14088c347: xor rdx, rax
    rdx = t1;

    // 0x14088c34a: imul rdx, rax
    rdx = t2;

    // 0x14088c34e: mov rcx, rdx
    rcx = v2807;

    // 0x14088c351: shr rcx, 0x3c
    rcx = t3;

    // 0x14088c355: mov rdi, rdx
    rdi = v2807;

    // 0x14088c358: shr rdi, 0x20
    rdi = t4;

    // 0x14088c35c: shr rdi, cl
    rdi = t5;

    // 0x14088c35f: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x14088c367: xor rdi, rdx
    rdi = t6;

    // 0x14088c36a: imul rdi, rax
    rdi = t7;

    // 0x14088c378: mov rdx, rsi
    rdx = v2798;

    // 0x14088c37b: mov r9, rsi
    r9 = v2798;

    // 0x14088c37e: xor rdx, rax
    rdx = t8;

    // 0x14088c381: imul rdx, rax
    rdx = t9;

    // 0x14088c385: mov rcx, rdx
    rcx = v2862;

    // 0x14088c388: shr rcx, 0x3c
    rcx = t10;

    // 0x14088c38c: mov rsi, rdx
    rsi = v2862;

    // 0x14088c38f: shr rsi, 0x20
    rsi = t11;

    // 0x14088c393: shr rsi, cl
    rsi = t12;

    // 0x14088c396: xor rsi, rdx
    rsi = t13;

    // 0x14088c399: imul rsi, rax
    rsi = t14;

    // 0x14088c39d: xor rsi, rdi
    rsi = t15;

    // 0x14088c3a0: mov rbx, rdi
    rbx = v2845;

    // 0x14088c3ad: xor rax, rsi
    rax = t16;

    // 0x14088c3ba: mov rsi, r10
    rsi = v2836;

    // 0x14088c3bd: xor rsi, rdx
    rsi = t17;

    // 0x14088c3c0: imul rsi, rdx
    rsi = t18;

    // 0x14088c3c4: mov rcx, rsi
    rcx = v2931;

    // 0x14088c3c7: shr rcx, 0x3c
    rcx = t19;

    // 0x14088c3cb: mov r14, rsi
    r14 = v2931;

    // 0x14088c3ce: shr r14, 0x20
    r14 = t20;

    // 0x14088c3d2: shr r14, cl
    r14 = t21;

    // 0x14088c3df: mov r8, r10
    r8 = v2836;

    // 0x14088c3e2: mov r11, r10
    r11 = v2836;

    // 0x14088c3e5: xor r8, rdi
    r8 = t22;

    // 0x14088c3e8: imul r8, rdi
    r8 = t23;

    // 0x14088c3ec: mov rcx, r8
    rcx = v2973;

    // 0x14088c3ef: shr rcx, 0x3c
    rcx = t24;

    // 0x14088c3f3: mov r10, r8
    r10 = v2973;

    // 0x14088c3f6: shr r10, 0x20
    r10 = t25;

    // 0x14088c3fa: shr r10, cl
    r10 = t26;

    // 0x14088c3fd: xor r14, rsi
    r14 = t27;

    // 0x14088c400: imul r14, rdx
    r14 = t28;

    // 0x14088c404: xor r10, r8
    r10 = t29;

    // 0x14088c407: imul r10, rdi
    r10 = t30;

    // 0x14088c40b: xor r10, r14
    r10 = t31;

    // 0x14088c40e: mov r8, r14
    r8 = v3009;

    // 0x14088c41b: xor rdi, r10
    rdi = t32;

    // 0x14088c428: mov rsi, r11
    rsi = v2964;

    // 0x14088c42b: mov r14, r11
    r14 = v2964;

    // 0x14088c435: xor rsi, rdx
    rsi = t33;

    // 0x14088c438: imul rsi, rdx
    rsi = t34;

    // 0x14088c43c: mov rcx, rsi
    rcx = v3066;

    // 0x14088c43f: shr rcx, 0x3c
    rcx = t35;

    // 0x14088c443: mov r10, rsi
    r10 = v3066;

    // 0x14088c446: shr r10, 0x20
    r10 = t36;

    // 0x14088c44a: shr r10, cl
    r10 = t37;

    // 0x14088c44d: xor r10, rsi
    r10 = t38;

    // 0x14088c450: imul r10, rdx
    r10 = t39;

    // 0x14088c454: xor r10, r8
    r10 = t40;

    // 0x14088c457: mov r15, r8
    r15 = v3031;

    // 0x14088c468: xor r8, r10
    r8 = t41;

    // 0x14088c47c: mov r10, r9
    r10 = v2853;

    // 0x14088c47f: xor r10, rdx
    r10 = t42;

    // 0x14088c482: imul r10, rdx
    r10 = t43;

    // 0x14088c486: mov rcx, r10
    rcx = v3157;

    // 0x14088c489: shr rcx, 0x3c
    rcx = t44;

    // 0x14088c48d: mov rsi, r10
    rsi = v3157;

    // 0x14088c490: shr rsi, 0x20
    rsi = t45;

    // 0x14088c494: shr rsi, cl
    rsi = t46;

    // 0x14088c497: xor rsi, r10
    rsi = t47;

    // 0x14088c49a: imul rsi, rdx
    rsi = t48;

    // 0x14088c49e: xor rsi, rbx
    rsi = t49;

    // 0x14088c4af: xor r14, r11
    r14 = t50;

    // 0x14088c4b2: imul r14, r11
    r14 = t51;

    // 0x14088c4b6: mov rcx, r14
    rcx = v3224;

    // 0x14088c4b9: shr rcx, 0x3c
    rcx = t52;

    // 0x14088c4bd: mov rdx, r14
    rdx = v3224;

    // 0x14088c4c0: shr rdx, 0x20
    rdx = t53;

    // 0x14088c4ce: shr rdx, cl
    rdx = t54;

    // 0x14088c4d1: xor r10, rsi
    r10 = t55;

    // 0x14088c4d4: xor rdx, r14
    rdx = t56;

    // 0x14088c4d7: imul rdx, r11
    rdx = t57;

    // 0x14088c4db: xor rdx, r15
    rdx = t58;

    // 0x14088c4e8: mov r14, r9
    r14 = v2853;

    // 0x14088c4eb: xor r14, rsi
    r14 = t59;

    // 0x14088c4ee: imul r14, rsi
    r14 = t60;

    // 0x14088c4f2: mov rcx, r14
    rcx = v3291;

    // 0x14088c4f5: shr rcx, 0x3c
    rcx = t61;

    // 0x14088c4f9: mov r15, r14
    r15 = v3291;

    // 0x14088c4fc: shr r15, 0x20
    r15 = t62;

    // 0x14088c500: shr r15, cl
    r15 = t63;

    // 0x14088c50d: xor r11, rdx
    r11 = t64;

    // 0x14088c510: xor r15, r14
    r15 = t65;

    // 0x14088c513: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14088c51b: imul r15, rsi
    r15 = t66;

    // 0x14088c52c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14088c54f: xor r15, rbx
    r15 = t67;

    // 0x14088c552: mov rbx, r12
    rbx = v2673;

    // 0x14088c565: sete r13b
    r13 = t68;

    // 0x14088c569: or r8, rdi
    r8 = t69;

    // 0x14088c56c: or r11, rax
    r11 = t70;

    // 0x14088c56f: or r11, r8
    r11 = t71;

    // 0x14088c574: or r11, r10
    r11 = t72;

    // 0x14088c577: sete al
    rax = t73;

    // 0x14088c57a: and r13d, eax
    r13 = t74;

    // 0x14088c585: imul rax, r13
    rax = t75;

    // 0x14088c595: mov r11, r9
    r11 = v3336;

    // 0x14088c5cf: sub r14, rax
    r14 = t76;

    // 0x14088c5d5: add rdx, rax
    rdx = t77;

    // 0x14088c5d8: imul r14, rsi
    r14 = v3576;

    // 0x14088c5dc: add rdx, r14
    rdx = t78;

    // 0x14088c5df: mov rsi, qword ptr [rbx + 0x88]
    rsi = v2058;

    // 0x14088c5ec: mov ecx, esi
    rcx = t79;

    // 0x14088c5ee: and ecx, r10d
    rcx = t80;

    // 0x14088c5f1: mov edi, esi
    rdi = t81;

    // 0x14088c5f3: and edi, 0x183fffbe
    rdi = t82;

    // 0x14088c5f9: add edi, edi
    rdi = t83;

    // 0x14088c5fb: lea eax, [rsi + 0x583fffbe]
    rax = t84;

    // 0x14088c601: and eax, r10d
    rax = t85;

    // 0x14088c604: neg edi
    rdi = t86;

    // 0x14088c606: add edi, esi
    rdi = t87;

    // 0x14088c608: add edi, 0x583fffbe
    rdi = t88;

    // 0x14088c60e: and edi, r10d
    rdi = t89;

    // 0x14088c611: mov r8, rsi
    r8 = v3612;

    // 0x14088c614: shr r8, 0x1f
    r8 = t90;

    // 0x14088c618: mov r14d, r8d
    r14 = t91;

    // 0x14088c61b: and r14d, r10d
    r14 = t92;

    // 0x14088c61e: mov r13, rsi
    r13 = v3612;

    // 0x14088c621: shr r13, 0x1e
    r13 = t93;

    // 0x14088c625: and r13d, 0x4a49fa11
    r13 = t94;

    // 0x14088c631: seta r12b
    r12 = t95;

    // 0x14088c637: adc r8d, 0x2524fd08
    r8 = t96;

    // 0x14088c63e: mov ecx, r8d
    rcx = t96;

    // 0x14088c641: sub ecx, r13d
    rcx = t97;

    // 0x14088c644: sub ecx, r12d
    rcx = t98;

    // 0x14088c647: mov eax, ecx
    rax = t98;

    // 0x14088c649: shl rcx, 0x1f
    rcx = t99;

    // 0x14088c64d: or rdi, rcx
    rdi = t100;

    // 0x14088c650: and eax, r10d
    rax = t101;

    // 0x14088c653: and r8d, r10d
    r8 = t102;

    // 0x14088c65d: mov rcx, rsi
    rcx = v3612;

    // 0x14088c660: shr rcx, 0x3e
    rcx = t103;

    // 0x14088c664: shr rsi, 0x3d
    rsi = t104;

    // 0x14088c668: and sil, 2
    rsi = t105;

    // 0x14088c66c: add r13d, r12d
    r13 = t106;

    // 0x14088c66f: neg r13d
    r13 = t107;

    // 0x14088c679: sete r13b
    r13 = t108;

    // 0x14088c67d: and r12b, r13b
    r12 = t109;

    // 0x14088c683: seta al
    rax = t110;

    // 0x14088c686: or al, r12b
    rax = t111;

    // 0x14088c689: or al, sil
    rax = t112;

    // 0x14088c68f: adc cl, 0
    rcx = t113;

    // 0x14088c692: not al
    rax = t114;

    // 0x14088c694: add al, cl
    rax = t115;

    // 0x14088c6a0: and rcx, rdi
    rcx = t116;

    // 0x14088c6a3: movzx eax, al
    rax = t117;

    // 0x14088c6a6: shl rax, 0x3e
    rax = t118;

    // 0x14088c6aa: or rcx, rax
    rcx = t119;

    // 0x14088c6ad: mov r8, rcx
    r8 = v3954;

    // 0x14088c6b7: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x14088c6c1: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x14088c6c9: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x14088c6d1: mov rdi, qword ptr [rbx + 0xc0]
    rdi = v2390;

    // 0x14088c6d8: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x14088c6e6: mov r13, qword ptr [rbx + 0xf0]
    r13 = v2406;

    // 0x14088c6f4: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x14088c710: mov ecx, dword ptr [rbx + 0x150]
    rcx = t120;

    // 0x14088c71d: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x14088c728: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x14088c73d: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x14088c771: add rcx, rdx
    rcx = t121;

    // 0x14088c799: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3355;

    // 0x14088c7a4: mov r12, r13
    r12 = v4202;

    // 0x14088c7c1: sub rax, rcx
    rax = v4265;

    // 0x14088c7c4: mov r13, qword ptr [rbp - 0x58]
    r13 = v3351;

    // 0x14088c7cb: add r8, rcx
    r8 = v4283;

    // 0x14088c7ce: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3493;

    // 0x14088c7d2: or rdx, rsi
    rdx = v4252;

    // 0x14088c7d9: add r8, rax
    r8 = v4291;

    // 0x14088c7fb: mov rcx, r10
    rcx = v4322;

    // 0x14088c7fe: mov r14, r10
    r14 = v4322;

    // 0x14088c81e: or r8, rcx
    r8 = v4337;

    // 0x14088c823: mov rcx, r14
    rcx = v4346;

    // 0x14088c844: or r8, rax
    r8 = v4450;

    // 0x14088c84e: mov rax, rbx
    rax = v4464;

    // 0x14088c85f: mov rcx, r9
    rcx = v4480;

    // 0x14088c865: add r8, rax
    r8 = v4457;

    // 0x14088c868: sub rcx, rax
    rcx = v4484;

    // 0x14088c88a: mov rcx, r10
    rcx = v4512;

    // 0x14088c88d: mov rsi, r10
    rsi = v4512;

    // 0x14088c8ad: or r8, rcx
    r8 = v4527;

    // 0x14088c8b3: mov rcx, rsi
    rcx = v4538;

    // 0x14088c8ca: or r8, rax
    r8 = v4640;

    // 0x14088c8cd: mov rax, rbx
    rax = v4464;

    // 0x14088c8d3: mov r15, r12
    r15 = v4233;

    // 0x14088c8fb: mov r12, r9
    r12 = v4480;

    // 0x14088c904: add r8, rax
    r8 = v4647;

    // 0x14088c907: sub r12, rax
    r12 = v4709;

    // 0x14088c920: sub rcx, r14
    rcx = v4754;

    // 0x14088c931: add r10, r14
    r10 = v4774;

    // 0x14088c934: add r10, rcx
    r10 = v4793;

    // 0x14088c956: mov rax, rbx
    rax = v4679;

    // 0x14088c983: mov r12, qword ptr [rbp - 0x18]
    r12 = v3355;

    // 0x14088c98b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3450;

    // 0x14088c98f: imul rsi, rbx
    rsi = t122;

    // 0x14088c996: sub rdi, rsi
    rdi = t123;

    // 0x14088c99d: add r8, rcx
    r8 = v4826;

    // 0x14088c9ad: sub rdi, r13
    rdi = t124;

    // 0x14088c9b0: add rcx, rdi
    rcx = t125;

    // 0x14088c9b3: mov r9, qword ptr [rbp - 0x30]
    r9 = v3523;

    // 0x14088c9b7: imul rcx, r9
    rcx = v4928;

    // 0x14088c9bb: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3549;

    // 0x14088c9c2: sub rdx, rcx
    rdx = t126;

    // 0x14088c9c5: sub rdx, rsi
    rdx = t127;

    // 0x14088c9cb: mov r10, r13
    r10 = v4281;

    // 0x14088c9ce: add rax, rsi
    rax = t128;

    // 0x14088c9d1: add rax, rcx
    rax = t129;

    // 0x14088c9d4: mov r13, qword ptr [rbp - 0x10]
    r13 = v4252;

    // 0x14088c9dc: add rax, rdx
    rax = v4986;

    // 0x14088ca18: mov rsi, r12
    rsi = v4872;

    // 0x14088ca22: mov r8, rsi
    r8 = v5055;

    // 0x14088ca32: imul rdx, rbx
    rdx = t130;

    // 0x14088ca36: mov r12, rbx
    r12 = v4876;

    // 0x14088ca3c: sub rcx, rdx
    rcx = t131;

    // 0x14088ca4d: add r8, rsi
    r8 = v5101;

    // 0x14088ca50: add r8, rcx
    r8 = t132;

    // 0x14088ca56: mov rbx, r9
    rbx = v4936;

    // 0x14088ca59: imul r8, r9
    r8 = v5111;

    // 0x14088ca5d: sub rax, r8
    rax = t133;

    // 0x14088ca60: sub rax, rdx
    rax = t134;

    // 0x14088ca66: add r14, rdx
    r14 = t135;

    // 0x14088ca69: add r14, r8
    r14 = t136;

    // 0x14088ca70: add r14, rax
    r14 = v5165;

    // 0x14088cab8: imul rdx, r9
    rdx = v5224;

    // 0x14088cad0: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2853;

    // 0x14088cad7: xor rsi, rax
    rsi = t137;

    // 0x14088cada: imul rsi, rax
    rsi = t138;

    // 0x14088cade: mov rcx, rsi
    rcx = v5284;

    // 0x14088cae1: shr rcx, 0x3c
    rcx = t139;

    // 0x14088cae5: mov rdx, rsi
    rdx = v5284;

    // 0x14088cae8: shr rdx, 0x20
    rdx = t140;

    // 0x14088caec: shr rdx, cl
    rdx = t141;

    // 0x14088caef: xor rdx, rsi
    rdx = t142;

    // 0x14088cafc: mov r8, qword ptr [rbp - 0x98]
    r8 = v2964;

    // 0x14088cb03: xor r8, rsi
    r8 = t143;

    // 0x14088cb06: imul r8, rsi
    r8 = t144;

    // 0x14088cb0a: mov rcx, r8
    rcx = v5331;

    // 0x14088cb0d: shr rcx, 0x3c
    rcx = t145;

    // 0x14088cb11: mov rdi, r8
    rdi = v5331;

    // 0x14088cb14: shr rdi, 0x20
    rdi = t146;

    // 0x14088cb18: shr rdi, cl
    rdi = t147;

    // 0x14088cb1b: imul rdx, rax
    rdx = t148;

    // 0x14088cb1f: xor rdx, qword ptr [rbp - 8]
    rdx = t149;

    // 0x14088cb23: xor rdi, r8
    rdi = t150;

    // 0x14088cb26: imul rdi, rsi
    rdi = t151;

    // 0x14088cb2a: xor rdi, qword ptr [rbp - 0x50]
    rdi = t152;

    // 0x14088cb31: mov r13, r11
    r13 = v3483;

    // 0x14088cb51: mov r9, qword ptr [rbp - 0x80]
    r9 = v5010;

    // 0x14088cb55: mov r8, r9
    r8 = v5425;

    // 0x14088cb58: xor r8, rsi
    r8 = v5423;

    // 0x14088cb5f: mov rcx, r8
    rcx = v5436;

    // 0x14088cb66: mov rax, r8
    rax = v5436;

    // 0x14088cb70: add rdi, rdx
    rdi = t153;

    // 0x14088cb8b: mov rsi, r9
    rsi = v5425;

    // 0x14088cb8e: mov r10, r9
    r10 = v5425;

    // 0x14088cb91: xor rsi, rdx
    rsi = v5495;

    // 0x14088cb98: mov rcx, rsi
    rcx = v5508;

    // 0x14088cb9f: mov r9, rsi
    r9 = v5508;

    // 0x14088cbca: mov rsi, r10
    rsi = v5499;

    // 0x14088cbcd: xor rsi, rdx
    rsi = v5564;

    // 0x14088cbd4: mov rcx, rsi
    rcx = v5575;

    // 0x14088cbdb: mov r9, rsi
    r9 = v5575;

    // 0x14088cc06: add rdx, rdi
    rdx = t154;

    // 0x14088cc09: imul rdx, r12
    rdx = t155;

    // 0x14088cc20: mov r9, r10
    r9 = v5499;

    // 0x14088cc23: mov rdi, r10
    rdi = v5499;

    // 0x14088cc26: xor r9, r8
    r9 = v5661;

    // 0x14088cc2d: mov rcx, r9
    rcx = v5674;

    // 0x14088cc34: mov r10, r9
    r10 = v5674;

    // 0x14088cc5f: mov r9, rcx
    r9 = v5735;

    // 0x14088cc73: mov r8, rdi
    r8 = v5665;

    // 0x14088cc76: xor r8, rsi
    r8 = v5755;

    // 0x14088cc7d: mov rcx, r8
    rcx = v5766;

    // 0x14088cc84: mov rdi, r8
    rdi = v5766;

    // 0x14088cc9f: mov rax, rdi
    rax = v5806;

    // 0x14088cca2: sub rax, rdx
    rax = t156;

    // 0x14088ccaf: add rsi, rax
    rsi = t157;

    // 0x14088ccb6: add rsi, rdx
    rsi = v5641;

    // 0x14088ccc3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4811;

    // 0x14088ccc7: mov r8, rdi
    r8 = v5858;

    // 0x14088ccca: xor r8, rdx
    r8 = v5856;

    // 0x14088ccd1: mov rcx, r8
    rcx = v5869;

    // 0x14088ccd8: mov rax, r8
    rax = v5869;

    // 0x14088ccec: mov r10, rdi
    r10 = v5858;

    // 0x14088ccef: mov r14, rdi
    r14 = v5858;

    // 0x14088ccf2: xor r10, r9
    r10 = v5898;

    // 0x14088ccf9: mov rcx, r10
    rcx = v5911;

    // 0x14088cd00: mov r11, r10
    r11 = v5911;

    // 0x14088cd32: mov r9, rdi
    r9 = v5858;

    // 0x14088cd35: xor r9, r8
    r9 = v5978;

    // 0x14088cd3c: mov rcx, r9
    rcx = v5989;

    // 0x14088cd43: mov r10, r9
    r10 = v5989;

    // 0x14088cd64: mov r9, rbx
    r9 = v5127;

    // 0x14088cd74: sub r13, rsi
    r13 = t158;

    // 0x14088cd81: imul r13, rdi
    r13 = v6056;

    // 0x14088cd95: mov r10, r14
    r10 = v5902;

    // 0x14088cd98: xor r10, r8
    r10 = v6090;

    // 0x14088cd9f: mov rcx, r10
    rcx = v6101;

    // 0x14088cda6: mov r11, r10
    r11 = v6101;

    // 0x14088cdad: shr r11, cl
    r11 = v6116;

    // 0x14088cdda: mov r10, r14
    r10 = v5902;

    // 0x14088cddd: xor r10, r8
    r10 = v6174;

    // 0x14088cde4: mov rcx, r10
    rcx = v6185;

    // 0x14088cdeb: mov r11, r10
    r11 = v6185;

    // 0x14088ce08: sub r11, rsi
    r11 = t159;

    // 0x14088ce0b: sub r11, r13
    r11 = t160;

    // 0x14088ce18: add rdx, r11
    rdx = t161;

    // 0x14088ce2a: lea rcx, [rdx + r13]
    rcx = v6077;

    // 0x14088ce32: add rcx, rsi
    rcx = t162;

    // 0x14088ce3f: sub r15, rcx
    r15 = t163;

    // 0x14088ce46: add rcx, r15
    rcx = v6315;

    // 0x14088ce53: sub rax, rcx
    rax = t164;

    // 0x14088ce60: mov r9, qword ptr [rbp - 0x78]
    r9 = v4081;

    // 0x14088ce64: mov r10, r9
    r10 = v6357;

    // 0x14088ce67: xor r10, r8
    r10 = t165;

    // 0x14088ce6a: imul r10, r8
    r10 = t166;

    // 0x14088ce6e: mov rcx, r10
    rcx = v6368;

    // 0x14088ce71: shr rcx, 0x3c
    rcx = t167;

    // 0x14088ce75: mov r11, r10
    r11 = v6368;

    // 0x14088ce78: shr r11, 0x20
    r11 = t168;

    // 0x14088ce7c: shr r11, cl
    r11 = t169;

    // 0x14088ce89: mov r14, r9
    r14 = v6357;

    // 0x14088ce8c: xor r14, rbx
    r14 = t170;

    // 0x14088ce8f: imul r14, rbx
    r14 = t171;

    // 0x14088ce93: mov rcx, r14
    rcx = v6408;

    // 0x14088ce96: shr rcx, 0x3c
    rcx = t172;

    // 0x14088ce9a: mov r12, r14
    r12 = v6408;

    // 0x14088ce9d: shr r12, 0x20
    r12 = t173;

    // 0x14088cea1: shr r12, cl
    r12 = t174;

    // 0x14088cea4: xor r11, r10
    r11 = t175;

    // 0x14088cea7: imul r11, r8
    r11 = t176;

    // 0x14088ceab: xor r12, r14
    r12 = t177;

    // 0x14088ceae: imul r12, rbx
    r12 = t178;

    // 0x14088ceb2: xor r12, r11
    r12 = t179;

    // 0x14088cebf: xor r8, r12
    r8 = t180;

    // 0x14088cecc: mov rbx, r9
    rbx = v6357;

    // 0x14088cecf: xor rbx, r10
    rbx = t181;

    // 0x14088ced2: imul rbx, r10
    rbx = t182;

    // 0x14088ced6: mov rcx, rbx
    rcx = v6486;

    // 0x14088ced9: shr rcx, 0x3c
    rcx = t183;

    // 0x14088cedd: mov r14, rbx
    r14 = v6486;

    // 0x14088cee0: shr r14, 0x20
    r14 = t184;

    // 0x14088cee4: shr r14, cl
    r14 = t185;

    // 0x14088cee7: xor r14, rbx
    r14 = t186;

    // 0x14088ceea: imul r14, r10
    r14 = t187;

    // 0x14088ceee: xor r14, r11
    r14 = t188;

    // 0x14088cefb: xor rcx, r14
    rcx = t189;

    // 0x14088cefe: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3483;

    // 0x14088cf08: mov r10, qword ptr [rbp - 0x10]
    r10 = v4252;

    // 0x14088cf1a: or rcx, r8
    rcx = t190;

    // 0x14088cf1d: sete bl
    rbx = t191;

    // 0x14088cf2d: mov r8, r9
    r8 = v6357;

    // 0x14088cf30: xor r8, rdi
    r8 = t192;

    // 0x14088cf33: imul r8, rdi
    r8 = t193;

    // 0x14088cf37: mov rcx, r8
    rcx = v6599;

    // 0x14088cf3a: shr rcx, 0x3c
    rcx = t194;

    // 0x14088cf3e: mov r10, r8
    r10 = v6599;

    // 0x14088cf41: shr r10, 0x20
    r10 = t195;

    // 0x14088cf45: shr r10, cl
    r10 = t196;

    // 0x14088cf48: xor r10, r8
    r10 = t197;

    // 0x14088cf4b: imul r10, rdi
    r10 = t198;

    // 0x14088cf4f: xor r10, r11
    r10 = t199;

    // 0x14088cf64: sete dil
    rdi = t200;

    // 0x14088cf6d: mov r10, rdi
    r10 = v6662;

    // 0x14088cf7a: mov r8, r9
    r8 = v6357;

    // 0x14088cf7d: mov r12, r9
    r12 = v6357;

    // 0x14088cf80: xor r8, rdi
    r8 = t201;

    // 0x14088cf83: imul r8, rdi
    r8 = t202;

    // 0x14088cf87: mov rcx, r8
    rcx = v6684;

    // 0x14088cf8a: shr rcx, 0x3c
    rcx = t203;

    // 0x14088cf8e: mov r9, r8
    r9 = v6684;

    // 0x14088cf91: shr r9, 0x20
    r9 = t204;

    // 0x14088cf95: shr r9, cl
    r9 = t205;

    // 0x14088cf98: xor r9, r8
    r9 = t206;

    // 0x14088cf9b: imul r9, rdi
    r9 = t207;

    // 0x14088cf9f: xor r9, r11
    r9 = t208;

    // 0x14088cfa9: mov rcx, r9
    rcx = v6724;

    // 0x14088cfac: sub rcx, rsi
    rcx = t209;

    // 0x14088cfaf: sub rcx, r13
    rcx = t210;

    // 0x14088cfb2: sub rcx, rdx
    rcx = v6752;

    // 0x14088cfb5: sub rcx, r15
    rcx = v6760;

    // 0x14088cfb8: sub rcx, rax
    rcx = v6768;

    // 0x14088cfc5: add rdx, rcx
    rdx = t211;

    // 0x14088cfc8: add rsi, qword ptr [rbp - 0xd8]
    rsi = t212;

    // 0x14088cfcf: add rsi, qword ptr [rbp - 8]
    rsi = t213;

    // 0x14088cfd3: add rsi, r15
    rsi = v6802;

    // 0x14088cfd6: add rsi, rax
    rsi = v6810;

    // 0x14088cfe3: add rax, rsi
    rax = t214;

    // 0x14088cfea: mov rbx, r10
    rbx = v6669;

    // 0x14088cfed: add rax, rdx
    rax = v6828;

    // 0x14088cffe: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3987;

    // 0x14088d002: imul rax, rdx
    rax = t215;

    // 0x14088d010: imul r13, rdx
    r13 = t216;

    // 0x14088d014: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5010;

    // 0x14088d018: sub rdx, rsi
    rdx = v6863;

    // 0x14088d01b: mov r8, qword ptr [rbp - 0x70]
    r8 = v3450;

    // 0x14088d01f: mov rcx, r8
    rcx = v6885;

    // 0x14088d022: imul rcx, rdx
    rcx = t217;

    // 0x14088d026: add rsi, rcx
    rsi = v6889;

    // 0x14088d029: sub rax, rsi
    rax = t218;

    // 0x14088d02c: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5735;

    // 0x14088d037: add rcx, rax
    rcx = v6889;

    // 0x14088d03a: sub rdx, rcx
    rdx = t219;

    // 0x14088d03d: mov r9, r14
    r9 = v6542;

    // 0x14088d049: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4811;

    // 0x14088d050: sub rdi, rsi
    rdi = t220;

    // 0x14088d053: sub r13, rsi
    r13 = t221;

    // 0x14088d056: lea rcx, [rsi + rax]
    rcx = v6893;

    // 0x14088d05a: sub rdi, rax
    rdi = v6959;

    // 0x14088d05d: sub r13, rax
    r13 = v6967;

    // 0x14088d060: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6064;

    // 0x14088d067: imul rdi, r11
    rdi = v6977;

    // 0x14088d06b: add rcx, rdi
    rcx = t222;

    // 0x14088d06e: sub rdx, rdi
    rdx = t223;

    // 0x14088d071: sub r13, rdi
    r13 = t224;

    // 0x14088d074: mov r14, qword ptr [rbp - 0x50]
    r14 = v6555;

    // 0x14088d078: or r14, qword ptr [rbp - 0x18]
    r14 = v6289;

    // 0x14088d080: mov r15, qword ptr [rbp - 0x38]
    r15 = v6216;

    // 0x14088d084: mov rsi, r15
    rsi = v7043;

    // 0x14088d087: or rsi, r14
    rsi = v7025;

    // 0x14088d08e: mov r14, rsi
    r14 = v7047;

    // 0x14088d098: add rcx, rdx
    rcx = v6999;

    // 0x14088d09b: sub r13, rdx
    r13 = v7015;

    // 0x14088d0a2: add r13, rcx
    r13 = v7071;

    // 0x14088d0b9: mov r13, r9
    r13 = v6931;

    // 0x14088d0c0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4000;

    // 0x14088d0c4: sub rdi, rax
    rdi = t225;

    // 0x14088d0d1: add rdi, rcx
    rdi = t226;

    // 0x14088d0d4: mov rdx, r10
    rdx = v6909;

    // 0x14088d0d7: or rdx, r8
    rdx = v6885;

    // 0x14088d0de: imul rdx, rdi
    rdx = t227;

    // 0x14088d0e2: mov rsi, r12
    rsi = v6675;

    // 0x14088d0e5: sub rsi, rax
    rsi = t228;

    // 0x14088d0e8: sub rsi, rdx
    rsi = t229;

    // 0x14088d0eb: add rsi, rcx
    rsi = t230;

    // 0x14088d0ee: sub rdi, rdx
    rdi = t231;

    // 0x14088d0f1: add rdx, rax
    rdx = t232;

    // 0x14088d0f4: imul rsi, r11
    rsi = v7191;

    // 0x14088d0f8: sub rdi, rsi
    rdi = t233;

    // 0x14088d0fb: add rdx, rsi
    rdx = t234;

    // 0x14088d108: add rcx, rdx
    rcx = t235;

    // 0x14088d10b: mov rax, r14
    rax = v7058;

    // 0x14088d10e: or rax, rbx
    rax = v6840;

    // 0x14088d115: mov r14, rbx
    r14 = v6840;

    // 0x14088d120: add rcx, rdi
    rcx = v7237;

    // 0x14088d134: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4737;

    // 0x14088d13b: mov rax, r11
    rax = v7303;

    // 0x14088d13e: xor rax, rsi
    rax = v7301;

    // 0x14088d145: mov rcx, rax
    rcx = v7314;

    // 0x14088d14c: mov rdx, rax
    rdx = v7314;

    // 0x14088d163: mov r8, r11
    r8 = v7303;

    // 0x14088d166: xor r8, rdi
    r8 = v7350;

    // 0x14088d16d: mov rcx, r8
    rcx = v7361;

    // 0x14088d174: mov rax, r8
    rax = v7361;

    // 0x14088d196: mov rdi, r11
    rdi = v7303;

    // 0x14088d199: xor rdi, rsi
    rdi = v7412;

    // 0x14088d1a0: mov rcx, rdi
    rcx = v7423;

    // 0x14088d1a7: mov r8, rdi
    r8 = v7423;

    // 0x14088d1e2: mov rdi, r11
    rdi = v7303;

    // 0x14088d1e5: xor rdi, rsi
    rdi = v7495;

    // 0x14088d1ec: mov rcx, rdi
    rcx = v7506;

    // 0x14088d1f3: mov r8, rdi
    r8 = v7506;

    // 0x14088d214: mov r10, qword ptr [rbp - 0x60]
    r10 = v4155;

    // 0x14088d218: add r10, r11
    r10 = v7562;

    // 0x14088d221: mov rdx, r11
    rdx = v7303;

    // 0x14088d228: mov rdi, r11
    rdi = v7303;

    // 0x14088d29d: or rdx, qword ptr [rbp - 0x20]
    rdx = v3493;

    // 0x14088d2a7: or rdx, qword ptr [rbp - 8]
    rdx = v7025;

    // 0x14088d2ab: or rdx, r14
    rdx = v7265;

    // 0x14088d2ae: or rdx, r15
    rdx = v7043;

    // 0x14088d2b1: mov rsi, rdx
    rsi = v7796;

    // 0x14088d2b4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3612;

    // 0x14088d2bb: sub rdx, r11
    rdx = v7805;

    // 0x14088d2c6: add rdx, r11
    rdx = v7303;

    // 0x14088d2d0: mov rdx, r11
    rdx = v7303;

    // 0x14088d2e9: imul rax, r10
    rax = v7564;

    // 0x14088d2ed: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4174;

    // 0x14088d2f4: sub rcx, rax
    rcx = t236;

    // 0x14088d30c: add rdx, rcx
    rdx = v7936;

    // 0x14088d313: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4811;

    // 0x14088d319: mov r11, qword ptr [rbp - 0x88]
    r11 = v4041;

    // 0x14088d320: or ecx, r11d
    rcx = t237;

    // 0x14088d323: lea eax, [rsi + r11]
    rax = t238;

    // 0x14088d327: mov edi, eax
    rdi = t238;

    // 0x14088d32b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2853;

    // 0x14088d332: or rcx, qword ptr [rbp - 0x98]
    rcx = t239;

    // 0x14088d33d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4015;

    // 0x14088d344: sub r8, rcx
    r8 = t240;

    // 0x14088d347: mov r13, qword ptr [rbp - 0x40]
    r13 = v7151;

    // 0x14088d34b: imul r13, r8
    r13 = t241;

    // 0x14088d358: and edi, edx
    rdi = t242;

    // 0x14088d35c: mov r10, rsi
    r10 = v7959;

    // 0x14088d35f: mov r14, rsi
    r14 = v7959;

    // 0x14088d372: mov rdx, r11
    rdx = v7963;

    // 0x14088d375: shr rdx, 0x1e
    rdx = t243;

    // 0x14088d379: lea ebx, [r10 + rdx]
    rbx = t244;

    // 0x14088d37d: or r10d, edx
    r10 = t245;

    // 0x14088d384: seta sil
    rsi = t246;

    // 0x14088d38c: seta cl
    rcx = t247;

    // 0x14088d38f: add ebx, esi
    rbx = t248;

    // 0x14088d391: mov edi, ebx
    rdi = t248;

    // 0x14088d393: and edi, r9d
    rdi = t249;

    // 0x14088d396: sub ebx, r10d
    rbx = t250;

    // 0x14088d399: sub ebx, ecx
    rbx = t251;

    // 0x14088d39b: and r9d, ebx
    r9 = t252;

    // 0x14088d39e: shl rbx, 0x1e
    rbx = t253;

    // 0x14088d3a2: or rax, rbx
    rax = v8169;

    // 0x14088d3a5: shr r11, 0x3c
    r11 = t254;

    // 0x14088d3bb: or bl, r11b
    rbx = t255;

    // 0x14088d3c1: seta r11b
    r11 = t256;

    // 0x14088d3cf: mov r15, qword ptr [rbp - 0x110]
    r15 = v5177;

    // 0x14088d3d6: mov r14, qword ptr [rbp - 0x108]
    r14 = v5254;

    // 0x14088d3e1: add edx, esi
    rdx = t257;

    // 0x14088d3e9: sete dl
    rdx = t258;

    // 0x14088d3ec: and sil, dl
    rsi = t259;

    // 0x14088d3ef: or sil, r11b
    rsi = t260;

    // 0x14088d3f5: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3391;

    // 0x14088d3fc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6842;

    // 0x14088d403: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7091;

    // 0x14088d40e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7282;

    // 0x14088d419: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7940;

    // 0x14088d421: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7830;

    // 0x14088d42f: seta dl
    rdx = t261;

    // 0x14088d432: add r10d, ecx
    r10 = t262;

    // 0x14088d435: neg r10d
    r10 = t263;

    // 0x14088d43f: sete dil
    rdi = t264;

    // 0x14088d443: mov r9, qword ptr [rbp - 0x28]
    r9 = v8201;

    // 0x14088d447: add r9b, byte ptr [rbp - 0x88]
    r9 = t265;

    // 0x14088d44e: add r9b, sil
    r9 = t266;

    // 0x14088d451: and cl, dil
    rcx = t267;

    // 0x14088d454: or cl, dl
    rcx = t268;

    // 0x14088d456: add cl, bl
    rcx = t269;

    // 0x14088d458: sub r9b, cl
    r9 = t270;

    // 0x14088d465: and rax, rcx
    rax = t271;

    // 0x14088d468: movzx ecx, r9b
    rcx = t272;

    // 0x14088d46c: shl rcx, 0x3c
    rcx = t273;

    // 0x14088d470: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7988;

    // 0x14088d474: add rdx, r13
    rdx = t274;

    // 0x14088d477: sub rax, rdx
    rax = t275;

    // 0x14088d47a: add rax, rcx
    rax = t276;

    // 0x14088d47d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6064;

    // 0x14088d484: imul rax, r9
    rax = v8477;

    // 0x14088d488: add r13, rax
    r13 = t277;

    // 0x14088d48b: sub r8, r13
    r8 = t278;

    // 0x14088d4a0: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t279;

    // 0x14088d4a8: sub rcx, rdx
    rcx = t280;

    // 0x14088d4ab: sub rcx, r8
    rcx = v8517;

    // 0x14088d4ae: sub rcx, rax
    rcx = t281;

    // 0x14088d4b1: add rax, rdx
    rax = t282;

    // 0x14088d4b4: add rax, r8
    rax = v8541;

    // 0x14088d4b7: mov r12, qword ptr [rbp - 0x30]
    r12 = v6840;

    // 0x14088d4bf: add rax, rcx
    rax = v8549;

    // 0x14088d4d3: mov rax, qword ptr [rbp - 0x140]
    rax = v4028;

    // 0x14088d4de: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3954;

    // 0x14088d4e5: sub rax, rsi
    rax = t283;

    // 0x14088d4e8: mov rdx, rax
    rdx = v8592;

    // 0x14088d4eb: mov r8, qword ptr [rbp - 0x70]
    r8 = v3450;

    // 0x14088d4ef: imul rdx, r8
    rdx = t284;

    // 0x14088d4f3: add rsi, rdx
    rsi = t285;

    // 0x14088d4f6: sub rcx, rsi
    rcx = t286;

    // 0x14088d4f9: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5735;

    // 0x14088d504: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4512;

    // 0x14088d50b: sub rdi, rsi
    rdi = t286;

    // 0x14088d50e: add rsi, rcx
    rsi = v8608;

    // 0x14088d511: sub rdi, rcx
    rdi = v8632;

    // 0x14088d514: add rcx, rdx
    rcx = v8604;

    // 0x14088d517: sub rax, rcx
    rax = t287;

    // 0x14088d51a: imul rdi, r9
    rdi = v8648;

    // 0x14088d51e: mov r13, r9
    r13 = v8485;

    // 0x14088d521: add rsi, rdi
    rsi = t288;

    // 0x14088d524: sub rax, rdi
    rax = t289;

    // 0x14088d52c: add rax, rsi
    rax = v8678;

    // 0x14088d536: mov rax, qword ptr [rbp - 0x98]
    rax = v2964;

    // 0x14088d53d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4322;

    // 0x14088d544: sub rax, rcx
    rax = v8717;

    // 0x14088d54c: add rax, rcx
    rax = v8719;

    // 0x14088d556: mov rax, qword ptr [rbp - 0xa8]
    rax = v3483;

    // 0x14088d561: mov rbx, qword ptr [rbp - 0x150]
    rbx = v4054;

    // 0x14088d568: mov rcx, rbx
    rcx = v8769;

    // 0x14088d575: or rax, rcx
    rax = v8780;

    // 0x14088d587: sub rdx, qword ptr [rbp - 0x78]
    rdx = t290;

    // 0x14088d595: add r14, rdx
    r14 = t291;

    // 0x14088d5a6: sub rsi, rbx
    rsi = v8815;

    // 0x14088d5a9: mov rdi, r8
    rdi = v8602;

    // 0x14088d5ac: imul rsi, r8
    rsi = t292;

    // 0x14088d5b0: imul r14, r8
    r14 = t293;

    // 0x14088d5be: imul rdx, r8
    rdx = t294;

    // 0x14088d5cc: imul r10, r8
    r10 = t295;

    // 0x14088d5d0: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7988;

    // 0x14088d5d4: imul rdi, rcx
    rdi = t296;

    // 0x14088d5e2: imul r8, rdi
    r8 = t297;

    // 0x14088d5f0: imul r9, rdi
    r9 = t298;

    // 0x14088d5f4: add r8, rcx
    r8 = t299;

    // 0x14088d601: imul rdi, rcx
    rdi = t300;

    // 0x14088d605: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2853;

    // 0x14088d60c: sub r11, rcx
    r11 = t301;

    // 0x14088d60f: add rdi, r9
    rdi = t302;

    // 0x14088d612: add r11, r9
    r11 = t303;

    // 0x14088d615: mov r9, r15
    r9 = v8624;

    // 0x14088d61c: add r8, rdi
    r8 = v8867;

    // 0x14088d61f: sub r11, rdi
    r11 = v8899;

    // 0x14088d622: mov r15, r13
    r15 = v8676;

    // 0x14088d625: mov rcx, qword ptr [rbp - 8]
    rcx = v7025;

    // 0x14088d629: or rcx, r13
    rcx = v8676;

    // 0x14088d62c: or rcx, r12
    rcx = v8933;

    // 0x14088d62f: mov r13, qword ptr [rbp - 0x38]
    r13 = v6216;

    // 0x14088d633: or rcx, r13
    rcx = v8940;

    // 0x14088d636: imul r11, rcx
    r11 = v8921;

    // 0x14088d63a: add r11, r8
    r11 = t304;

    // 0x14088d63d: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3391;

    // 0x14088d65a: mov rax, rbx
    rax = v8769;

    // 0x14088d65d: sub rdi, rbx
    rdi = v8983;

    // 0x14088d660: sub rdi, rsi
    rdi = t305;

    // 0x14088d667: add rdi, rsi
    rdi = v8829;

    // 0x14088d66a: add rax, rdi
    rax = v9009;

    // 0x14088d66d: neg rdi
    rdi = t306;

    // 0x14088d670: imul rdi, rcx
    rdi = v9025;

    // 0x14088d674: add rdi, rax
    rdi = t307;

    // 0x14088d68e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4081;

    // 0x14088d692: sub rax, rdi
    rax = t308;

    // 0x14088d695: sub rax, r14
    rax = t309;

    // 0x14088d6a2: add rsi, rax
    rsi = t310;

    // 0x14088d6a9: add rsi, r14
    rsi = v8833;

    // 0x14088d6ac: add rdi, rsi
    rdi = t311;

    // 0x14088d6af: neg rsi
    rsi = t312;

    // 0x14088d6b2: imul rsi, rcx
    rsi = v9110;

    // 0x14088d6b6: add rsi, rdi
    rsi = t313;

    // 0x14088d6c1: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4094;

    // 0x14088d6c8: mov rax, qword ptr [rbp - 0x160]
    rax = v4068;

    // 0x14088d6cf: sub rcx, rax
    rcx = t314;

    // 0x14088d6d2: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7151;

    // 0x14088d6d6: imul rdi, rcx
    rdi = t315;

    // 0x14088d6da: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5010;

    // 0x14088d6de: sub rsi, rax
    rsi = t316;

    // 0x14088d6e1: add rax, rdi
    rax = t317;

    // 0x14088d6e4: sub rsi, rdi
    rsi = t318;

    // 0x14088d6e7: sub rcx, rdi
    rcx = t319;

    // 0x14088d6ea: imul rsi, r15
    rsi = v9177;

    // 0x14088d6ee: add rax, rsi
    rax = t320;

    // 0x14088d6f1: sub rcx, rsi
    rcx = t321;

    // 0x14088d6f9: add rcx, rax
    rcx = v9197;

    // 0x14088d704: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5465;

    // 0x14088d70b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5806;

    // 0x14088d712: sub rsi, rcx
    rsi = t322;

    // 0x14088d71f: add rax, rsi
    rax = t323;

    // 0x14088d726: add rax, rcx
    rax = v9236;

    // 0x14088d733: sub rcx, rax
    rcx = t324;

    // 0x14088d736: mov r11, qword ptr [rbp - 0x18]
    r11 = v6289;

    // 0x14088d748: sub rdi, rax
    rdi = t325;

    // 0x14088d74b: sub rdi, rcx
    rdi = v9288;

    // 0x14088d74e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6555;

    // 0x14088d756: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6724;

    // 0x14088d75d: sub rsi, rax
    rsi = t326;

    // 0x14088d760: sub rsi, rcx
    rsi = v9312;

    // 0x14088d763: sub rsi, rdi
    rsi = v9320;

    // 0x14088d766: mov r14, rsi
    r14 = v9328;

    // 0x14088d773: add rsi, r14
    rsi = t327;

    // 0x14088d776: add rax, qword ptr [rbp - 0xd8]
    rax = t328;

    // 0x14088d77d: add rax, rcx
    rax = v9348;

    // 0x14088d780: add rax, rdi
    rax = v9356;

    // 0x14088d78d: add rcx, rax
    rcx = t329;

    // 0x14088d790: mov r14, qword ptr [rbp - 0x30]
    r14 = v6840;

    // 0x14088d798: add rcx, rsi
    rcx = v9374;

    // 0x14088d7ad: add rax, r10
    rax = t330;

    // 0x14088d7b4: sub r10, rax
    r10 = v8845;

    // 0x14088d7c1: add rcx, r10
    rcx = t331;

    // 0x14088d7c4: imul rcx, r15
    rcx = v9431;

    // 0x14088d7c8: sub r10, rcx
    r10 = t332;

    // 0x14088d7d5: add rsi, r10
    rsi = t333;

    // 0x14088d7dc: sub r10, rsi
    r10 = v9443;

    // 0x14088d7e9: add rdi, r10
    rdi = t334;

    // 0x14088d7f0: sub r10, rdi
    r10 = v9465;

    // 0x14088d7fd: add r8, r10
    r8 = t335;

    // 0x14088d804: sub r10, r8
    r10 = v9487;

    // 0x14088d811: add r9, r10
    r9 = t336;

    // 0x14088d818: add rdx, qword ptr [rbp - 0xd0]
    rdx = t337;

    // 0x14088d81f: add rdx, rax
    rdx = v9531;

    // 0x14088d822: add rdx, rcx
    rdx = t338;

    // 0x14088d825: add rdx, rsi
    rdx = v9547;

    // 0x14088d828: add rdx, rdi
    rdx = v9555;

    // 0x14088d82b: add rdx, r8
    rdx = v9563;

    // 0x14088d82e: add rdx, r9
    rdx = v9571;

    // 0x14088d83b: add rax, rdx
    rax = t339;

    // 0x14088d83e: add rax, qword ptr [rbp - 0x10]
    rax = t340;

    // 0x14088d849: pop rbp
    rbp = v2057;

    // 0x140409316: mov rsp, r12
    rsp = v8968;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8310;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8323;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8336;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8349;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8563;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8698;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8733;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8960;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9037;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9122;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9217;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9637;

    // 0x14014ff7b: mov rax, rcx
    rax = v9631;

    // 0x14014ff88: mov r10, rsi
    r10 = v9765;

    // 0x14014ff8b: imul r10, r8
    r10 = t341;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9773;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t342;

    // 0x14014ff96: mov rcx, r10
    rcx = v9773;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t343;

    // 0x14014ff9d: shr rbx, cl
    rbx = t344;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9687;

    // 0x14014ffa3: xor rbx, r10
    rbx = t345;

    // 0x14014ffa6: imul rbx, r8
    rbx = t346;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t347;

    // 0x14014ffad: shl rax, 0x30
    rax = t348;

    // 0x14014ffb1: or rax, r9
    rax = t349;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t350;

    // 0x14014ffc9: neg rcx
    rcx = t351;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t352;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t353;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t354;

    // 0x14014fff8: imul rdx, rbx
    rdx = t355;

    // 0x140150003: sub r9, rdx
    r9 = t356;

    // 0x140150006: mov rdx, rax
    rdx = v9829;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t357;
    *(uint8_t*)0x7fff001fee4e = t358;
    *(uint8_t*)0x7fff001fee4d = t359;
    *(uint8_t*)0x7fff001fee4c = t360;
    *(uint8_t*)0x7fff001fee4b = t361;
    *(uint8_t*)0x7fff001fee4a = t362;
    *(uint8_t*)0x7fff001fee49 = t363;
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
    *(uint8_t*)0x7fff001fee77 = t364;
    *(uint8_t*)0x7fff001fee76 = t365;
    *(uint8_t*)0x7fff001fee75 = t366;
    *(uint8_t*)0x7fff001fee74 = t367;
    *(uint8_t*)0x7fff001fee73 = t368;
    *(uint8_t*)0x7fff001fee72 = t369;
    *(uint8_t*)0x7fff001fee71 = t370;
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
    *(uint8_t*)0x7fff001fee97 = t371;
    *(uint8_t*)0x7fff001fee96 = t372;
    *(uint8_t*)0x7fff001fee95 = t373;
    *(uint8_t*)0x7fff001fee94 = t374;
    *(uint8_t*)0x7fff001fee93 = t375;
    *(uint8_t*)0x7fff001fee92 = t376;
    *(uint8_t*)0x7fff001fee91 = t377;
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
    *(uint8_t*)0x7fff001feecf = t378;
    *(uint8_t*)0x7fff001feece = t379;
    *(uint8_t*)0x7fff001feecd = t380;
    *(uint8_t*)0x7fff001feecc = t381;
    *(uint8_t*)0x7fff001feecb = t382;
    *(uint8_t*)0x7fff001feeca = t383;
    *(uint8_t*)0x7fff001feec9 = t384;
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
    *(uint8_t*)0x7fff001fee27 = t385;
    *(uint8_t*)0x7fff001fee26 = t386;
    *(uint8_t*)0x7fff001fee25 = t387;
    *(uint8_t*)0x7fff001fee24 = t388;
    *(uint8_t*)0x7fff001fee23 = t389;
    *(uint8_t*)0x7fff001fee22 = t390;
    *(uint8_t*)0x7fff001fee21 = t391;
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
    *(uint8_t*)0x7fff001fef2f = t392;
    *(uint8_t*)0x7fff001fef2e = t393;
    *(uint8_t*)0x7fff001fef2d = t394;
    *(uint8_t*)0x7fff001fef2c = t395;
    *(uint8_t*)0x7fff001fef2b = t396;
    *(uint8_t*)0x7fff001fef2a = t397;
    *(uint8_t*)0x7fff001fef29 = t398;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t399;
    *(uint8_t*)0x7fff001fef3e = t400;
    *(uint8_t*)0x7fff001fef3d = t401;
    *(uint8_t*)0x7fff001fef3c = t402;
    *(uint8_t*)0x7fff001fef3b = t403;
    *(uint8_t*)0x7fff001fef3a = t404;
    *(uint8_t*)0x7fff001fef39 = t405;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t406;
    *(uint8_t*)0x7fff001fef46 = t407;
    *(uint8_t*)0x7fff001fef45 = t408;
    *(uint8_t*)0x7fff001fef44 = t409;
    *(uint8_t*)0x7fff001fef43 = t410;
    *(uint8_t*)0x7fff001fef42 = t411;
    *(uint8_t*)0x7fff001fef41 = t412;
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
    *(uint8_t*)0x7fff001fef67 = t413;
    *(uint8_t*)0x7fff001fef66 = t414;
    *(uint8_t*)0x7fff001fef65 = t415;
    *(uint8_t*)0x7fff001fef64 = t416;
    *(uint8_t*)0x7fff001fef63 = t417;
    *(uint8_t*)0x7fff001fef62 = t418;
    *(uint8_t*)0x7fff001fef61 = t419;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t420;
    *(uint8_t*)0x7fff001fef96 = t421;
    *(uint8_t*)0x7fff001fef95 = t422;
    *(uint8_t*)0x7fff001fef94 = t423;
    *(uint8_t*)0x7fff001fef93 = t424;
    *(uint8_t*)0x7fff001fef92 = t425;
    *(uint8_t*)0x7fff001fef91 = t426;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t427;
    *(uint8_t*)0x7fff001fef9e = t428;
    *(uint8_t*)0x7fff001fef9d = t429;
    *(uint8_t*)0x7fff001fef9c = t430;
    *(uint8_t*)0x7fff001fef9b = t431;
    *(uint8_t*)0x7fff001fef9a = t432;
    *(uint8_t*)0x7fff001fef99 = t433;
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
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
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

    // 0x140488da4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14022785f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140227870: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14088c324: push rbp
    *(uint8_t*)0x7fff001fee37 = t413;
    *(uint8_t*)0x7fff001fee36 = t414;
    *(uint8_t*)0x7fff001fee35 = t415;
    *(uint8_t*)0x7fff001fee34 = t416;
    *(uint8_t*)0x7fff001fee33 = t417;
    *(uint8_t*)0x7fff001fee32 = t418;
    *(uint8_t*)0x7fff001fee31 = t419;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14088c42e: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t441;
    *(uint8_t*)0x7fff001fed9e = t442;
    *(uint8_t*)0x7fff001fed9d = t443;
    *(uint8_t*)0x7fff001fed9c = t444;
    *(uint8_t*)0x7fff001fed9b = t445;
    *(uint8_t*)0x7fff001fed9a = t446;
    *(uint8_t*)0x7fff001fed99 = t447;
    *(uint64_t*)0x7fff001fed98 = v2964;

    // 0x14088c45a: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t448;
    *(uint8_t*)0x7fff001fede6 = t449;
    *(uint8_t*)0x7fff001fede5 = t450;
    *(uint8_t*)0x7fff001fede4 = t451;
    *(uint8_t*)0x7fff001fede3 = t452;
    *(uint8_t*)0x7fff001fede2 = t453;
    *(uint8_t*)0x7fff001fede1 = t454;
    *(uint64_t*)0x7fff001fede0 = v3031;

    // 0x14088c475: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t455;
    *(uint8_t*)0x7fff001fed96 = t456;
    *(uint8_t*)0x7fff001fed95 = t457;
    *(uint8_t*)0x7fff001fed94 = t458;
    *(uint8_t*)0x7fff001fed93 = t459;
    *(uint8_t*)0x7fff001fed92 = t460;
    *(uint8_t*)0x7fff001fed91 = t461;
    *(uint64_t*)0x7fff001fed90 = v2853;

    // 0x14088c4a1: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t462;
    *(uint8_t*)0x7fff001fee2e = t463;
    *(uint8_t*)0x7fff001fee2d = t464;
    *(uint8_t*)0x7fff001fee2c = t465;
    *(uint8_t*)0x7fff001fee2b = t466;
    *(uint8_t*)0x7fff001fee2a = t467;
    *(uint8_t*)0x7fff001fee29 = t468;
    *(uint64_t*)0x7fff001fee28 = v2909;

    // 0x14088c53e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3355;

    // 0x14088c562: cmp r15, r12
    *(bytes<0>*)<sym> = t469;

    // 0x14088c57a: and r13d, eax
    *(bytes<0>*)<sym> = t470;

    // 0x14088c57d: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t471;
    *(uint8_t*)0x7fff001fedc6 = t472;
    *(uint8_t*)0x7fff001fedc5 = t473;
    *(uint8_t*)0x7fff001fedc4 = t474;
    *(uint8_t*)0x7fff001fedc3 = t475;
    *(uint8_t*)0x7fff001fedc2 = t476;
    *(uint8_t*)0x7fff001fedc1 = t477;
    *(uint64_t*)0x7fff001fedc0 = v3450;

    // 0x14088c598: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x888a2e74b079379;

    // 0x14088c59f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3493;

    // 0x14088c5af: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x888a2e74b07937a;

    // 0x14088c5b6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3523;

    // 0x14088c5c1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v3351;

    // 0x14088c5cb: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3549;

    // 0x14088c5ec: mov ecx, esi
    *(bytes<0>*)<sym> = t478;

    // 0x14088c5ee: and ecx, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x14088c5f1: mov edi, esi
    *(bytes<0>*)<sym> = t478;

    // 0x14088c5f3: and edi, 0x183fffbe
    *(bytes<0>*)<sym> = t480;

    // 0x14088c5f9: add edi, edi
    *(bytes<0>*)<sym> = t481;

    // 0x14088c5fb: lea eax, [rsi + 0x583fffbe]
    *(bytes<0>*)<sym> = t482;

    // 0x14088c601: and eax, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x14088c604: neg edi
    *(bytes<0>*)<sym> = t484;

    // 0x14088c606: add edi, esi
    *(bytes<0>*)<sym> = t485;

    // 0x14088c608: add edi, 0x583fffbe
    *(bytes<0>*)<sym> = t486;

    // 0x14088c60e: and edi, r10d
    *(bytes<0>*)<sym> = t487;

    // 0x14088c618: mov r14d, r8d
    *(bytes<0>*)<sym> = t488;

    // 0x14088c61b: and r14d, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x14088c625: and r13d, 0x4a49fa11
    *(bytes<0>*)<sym> = t490;

    // 0x14088c62f: cmp edi, eax
    *(bytes<0>*)<sym> = t491;

    // 0x14088c635: cmp eax, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x14088c637: adc r8d, 0x2524fd08
    *(bytes<0>*)<sym> = t493;

    // 0x14088c641: sub ecx, r13d
    *(bytes<0>*)<sym> = t494;

    // 0x14088c644: sub ecx, r12d
    *(bytes<0>*)<sym> = t495;

    // 0x14088c650: and eax, r10d
    *(bytes<0>*)<sym> = t496;

    // 0x14088c653: and r8d, r10d
    *(bytes<0>*)<sym> = t497;

    // 0x14088c656: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t498;
    *(uint8_t*)0x7fff001feda6 = t499;
    *(uint8_t*)0x7fff001feda5 = t500;
    *(uint8_t*)0x7fff001feda4 = t501;
    *(uint8_t*)0x7fff001feda3 = t502;
    *(uint8_t*)0x7fff001feda2 = t503;
    *(uint8_t*)0x7fff001feda1 = t504;
    *(uint64_t*)0x7fff001feda0 = v3612;

    // 0x14088c66c: add r13d, r12d
    *(bytes<0>*)<sym> = t505;

    // 0x14088c66f: neg r13d
    *(bytes<0>*)<sym> = t506;

    // 0x14088c672: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = t507;

    // 0x14088c680: cmp eax, r8d
    *(bytes<0>*)<sym> = t508;

    // 0x14088c68c: cmp r8d, r14d
    *(bytes<0>*)<sym> = t509;

    // 0x14088c6a3: movzx eax, al
    *(bytes<0>*)<sym> = t510;
    *(bytes<0>*)<sym> = t511;

    // 0x14088c6b0: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t512;
    *(uint8_t*)0x7fff001fecee = t513;
    *(uint8_t*)0x7fff001feced = t514;
    *(uint8_t*)0x7fff001fecec = t515;
    *(uint8_t*)0x7fff001feceb = t516;
    *(uint8_t*)0x7fff001fecea = t517;
    *(uint8_t*)0x7fff001fece9 = t518;
    *(uint64_t*)0x7fff001fece8 = v3954;

    // 0x14088c6ba: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xf7;
    *(uint8_t*)0x7fff001fed5e = 0x68;
    *(uint8_t*)0x7fff001fed5d = 0x3c;
    *(uint8_t*)0x7fff001fed5c = 0x4e;
    *(uint8_t*)0x7fff001fed5b = 0xfc;
    *(uint8_t*)0x7fff001fed5a = 0x8d;
    *(uint8_t*)0x7fff001fed59 = 0x69;
    *(uint64_t*)0x7fff001fed58 = v3974;

    // 0x14088c6c5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t519;
    *(uint8_t*)0x7fff001fedf6 = t520;
    *(uint8_t*)0x7fff001fedf5 = t521;
    *(uint8_t*)0x7fff001fedf4 = t522;
    *(uint8_t*)0x7fff001fedf3 = t523;
    *(uint8_t*)0x7fff001fedf2 = t524;
    *(uint8_t*)0x7fff001fedf1 = t525;
    *(uint64_t*)0x7fff001fedf0 = v3987;

    // 0x14088c6cd: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t526;
    *(uint8_t*)0x7fff001fedee = t527;
    *(uint8_t*)0x7fff001feded = t528;
    *(uint8_t*)0x7fff001fedec = t529;
    *(uint8_t*)0x7fff001fedeb = t530;
    *(uint8_t*)0x7fff001fedea = t531;
    *(uint8_t*)0x7fff001fede9 = t532;
    *(uint64_t*)0x7fff001fede8 = v4000;

    // 0x14088c6df: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t533;
    *(uint8_t*)0x7fff001fed6e = t534;
    *(uint8_t*)0x7fff001fed6d = t535;
    *(uint8_t*)0x7fff001fed6c = t536;
    *(uint8_t*)0x7fff001fed6b = t537;
    *(uint8_t*)0x7fff001fed6a = t538;
    *(uint8_t*)0x7fff001fed69 = t539;
    *(uint64_t*)0x7fff001fed68 = v4015;

    // 0x14088c6ed: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4028;

    // 0x14088c6fb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t540;
    *(uint8_t*)0x7fff001fedae = t541;
    *(uint8_t*)0x7fff001fedad = t542;
    *(uint8_t*)0x7fff001fedac = t543;
    *(uint8_t*)0x7fff001fedab = t544;
    *(uint8_t*)0x7fff001fedaa = t545;
    *(uint8_t*)0x7fff001feda9 = t546;
    *(uint64_t*)0x7fff001feda8 = v4041;

    // 0x14088c709: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4054;

    // 0x14088c710: mov ecx, dword ptr [rbx + 0x150]
    *(bytes<0>*)<sym> = t547;

    // 0x14088c716: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t548;
    *(uint8_t*)0x7fff001fecd6 = t549;
    *(uint8_t*)0x7fff001fecd5 = t550;
    *(uint8_t*)0x7fff001fecd4 = t551;
    *(uint8_t*)0x7fff001fecd3 = t424;
    *(uint8_t*)0x7fff001fecd2 = t425;
    *(uint8_t*)0x7fff001fecd1 = t426;
    *(uint64_t*)0x7fff001fecd0 = v4068;

    // 0x14088c724: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t552;
    *(uint8_t*)0x7fff001fedbe = t553;
    *(uint8_t*)0x7fff001fedbd = t554;
    *(uint8_t*)0x7fff001fedbc = t555;
    *(uint8_t*)0x7fff001fedbb = t556;
    *(uint8_t*)0x7fff001fedba = t557;
    *(uint8_t*)0x7fff001fedb9 = t558;
    *(uint64_t*)0x7fff001fedb8 = v4081;

    // 0x14088c72f: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t559;
    *(uint8_t*)0x7fff001fecde = t560;
    *(uint8_t*)0x7fff001fecdd = t561;
    *(uint8_t*)0x7fff001fecdc = t562;
    *(uint8_t*)0x7fff001fecdb = t563;
    *(uint8_t*)0x7fff001fecda = t564;
    *(uint8_t*)0x7fff001fecd9 = t565;
    *(uint64_t*)0x7fff001fecd8 = v4094;

    // 0x14088c736: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3391;

    // 0x14088c74b: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x7fff001fecc7 = t566;
    *(uint8_t*)0x7fff001fecc6 = t567;
    *(uint8_t*)0x7fff001fecc5 = t568;
    *(uint8_t*)0x7fff001fecc4 = t569;
    *(uint8_t*)0x7fff001fecc3 = t570;
    *(uint8_t*)0x7fff001fecc2 = t571;
    *(uint8_t*)0x7fff001fecc1 = t572;
    *(uint64_t*)0x7fff001fecc0 = v3961;

    // 0x14088c75c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4135;

    // 0x14088c76d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4155;

    // 0x14088c774: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t573;
    *(uint8_t*)0x7fff001fed16 = t574;
    *(uint8_t*)0x7fff001fed15 = t575;
    *(uint8_t*)0x7fff001fed14 = t576;
    *(uint8_t*)0x7fff001fed13 = t577;
    *(uint8_t*)0x7fff001fed12 = t578;
    *(uint8_t*)0x7fff001fed11 = t579;
    *(uint64_t*)0x7fff001fed10 = v4174;

    // 0x14088c7b3: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xf10b55a18616c478;

    // 0x14088c7ba: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4252;

    // 0x14088c801: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4322;

    // 0x14088c812: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x28;

    // 0x14088c82a: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088c890: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4512;

    // 0x14088c8a1: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x28;

    // 0x14088c8ba: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088c912: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4737;

    // 0x14088c92a: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v4013;

    // 0x14088c945: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4811;

    // 0x14088c9ed: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5010;

    // 0x14088ca73: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t580;
    *(uint8_t*)0x7fff001fed26 = t581;
    *(uint8_t*)0x7fff001fed25 = t582;
    *(uint8_t*)0x7fff001fed24 = t583;
    *(uint8_t*)0x7fff001fed23 = t584;
    *(uint8_t*)0x7fff001fed22 = t585;
    *(uint8_t*)0x7fff001fed21 = t586;
    *(uint64_t*)0x7fff001fed20 = v5177;

    // 0x14088cabf: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v5254;

    // 0x14088cb34: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xb7;
    *(uint8_t*)0x7fff001fed8e = 0xba;
    *(uint8_t*)0x7fff001fed8d = 0xdc;
    *(uint8_t*)0x7fff001fed8c = 0xce;
    *(uint8_t*)0x7fff001fed8b = 0x35;
    *(uint8_t*)0x7fff001fed8a = 0xe1;
    *(uint8_t*)0x7fff001fed89 = 0x32;
    *(uint64_t*)0x7fff001fed88 = v3483;

    // 0x14088cb73: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t587;
    *(uint8_t*)0x7fff001fed0e = t588;
    *(uint8_t*)0x7fff001fed0d = t589;
    *(uint8_t*)0x7fff001fed0c = t590;
    *(uint8_t*)0x7fff001fed0b = t591;
    *(uint8_t*)0x7fff001fed0a = t592;
    *(uint8_t*)0x7fff001fed09 = t593;
    *(uint64_t*)0x7fff001fed08 = v5465;

    // 0x14088cc52: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7c3bc86dbd511e21;

    // 0x14088cc62: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5735;

    // 0x14088cc98: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xdc;
    *(uint8_t*)0x7fff001fed1e = 0xc1;
    *(uint8_t*)0x7fff001fed1d = 0x4a;
    *(uint8_t*)0x7fff001fed1c = 0xb3;
    *(uint8_t*)0x7fff001fed1b = 0xcf;
    *(uint8_t*)0x7fff001fed1a = 0xbb;
    *(uint8_t*)0x7fff001fed19 = 0x2e;
    *(uint64_t*)0x7fff001fed18 = v5806;

    // 0x14088cd7a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6064;

    // 0x14088cdc9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x80aa9903d8dfa73b;

    // 0x14088cdfa: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6216;

    // 0x14088ce26: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6289;

    // 0x14088ce2e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t594;
    *(uint8_t*)0x7fff001fee2e = t595;
    *(uint8_t*)0x7fff001fee2d = t596;
    *(uint8_t*)0x7fff001fee2c = t597;
    *(uint8_t*)0x7fff001fee2b = t598;
    *(uint8_t*)0x7fff001fee2a = t599;
    *(uint8_t*)0x7fff001fee29 = t600;
    *(uint64_t*)0x7fff001fee28 = v6302;

    // 0x14088cf12: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6555;

    // 0x14088cf5c: cmp r10, rcx
    *(bytes<0>*)<sym> = t601;

    // 0x14088cfa2: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t602;
    *(uint8_t*)0x7fff001fed36 = t603;
    *(uint8_t*)0x7fff001fed35 = t604;
    *(uint8_t*)0x7fff001fed34 = t605;
    *(uint8_t*)0x7fff001fed33 = t606;
    *(uint8_t*)0x7fff001fed32 = t607;
    *(uint8_t*)0x7fff001fed31 = t608;
    *(uint64_t*)0x7fff001fed30 = v6724;

    // 0x14088cff0: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t609;
    *(uint8_t*)0x7fff001fee26 = t610;
    *(uint8_t*)0x7fff001fee25 = t611;
    *(uint8_t*)0x7fff001fee24 = t612;
    *(uint8_t*)0x7fff001fee23 = t613;
    *(uint8_t*)0x7fff001fee22 = t614;
    *(uint8_t*)0x7fff001fee21 = t615;
    *(uint64_t*)0x7fff001fee20 = v6842;

    // 0x14088d07c: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7025;

    // 0x14088d091: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7047;

    // 0x14088d0a5: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t616;
    *(uint8_t*)0x7fff001fed4e = t617;
    *(uint8_t*)0x7fff001fed4d = t618;
    *(uint8_t*)0x7fff001fed4c = t619;
    *(uint8_t*)0x7fff001fed4b = t620;
    *(uint8_t*)0x7fff001fed4a = t621;
    *(uint8_t*)0x7fff001fed49 = t622;
    *(uint64_t*)0x7fff001fed48 = v7091;

    // 0x14088d0da: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t623;
    *(uint8_t*)0x7fff001fedf6 = t624;
    *(uint8_t*)0x7fff001fedf5 = t625;
    *(uint8_t*)0x7fff001fedf4 = t626;
    *(uint8_t*)0x7fff001fedf3 = t475;
    *(uint8_t*)0x7fff001fedf2 = t476;
    *(uint8_t*)0x7fff001fedf1 = t477;
    *(uint64_t*)0x7fff001fedf0 = v7151;

    // 0x14088d111: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7247;

    // 0x14088d118: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6840;

    // 0x14088d123: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t627;
    *(uint8_t*)0x7fff001fed56 = t628;
    *(uint8_t*)0x7fff001fed55 = t629;
    *(uint8_t*)0x7fff001fed54 = t630;
    *(uint8_t*)0x7fff001fed53 = t631;
    *(uint8_t*)0x7fff001fed52 = t632;
    *(uint8_t*)0x7fff001fed51 = t633;
    *(uint64_t*)0x7fff001fed50 = v7282;

    // 0x14088d236: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088d25f: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088d26b: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088d279: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14088d2c2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7803;

    // 0x14088d2c9: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7830;

    // 0x14088d30f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7940;

    // 0x14088d320: or ecx, r11d
    *(bytes<0>*)<sym> = t634;

    // 0x14088d323: lea eax, [rsi + r11]
    *(bytes<0>*)<sym> = t634;

    // 0x14088d339: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t635;
    *(uint8_t*)0x7fff001fee16 = t636;
    *(uint8_t*)0x7fff001fee15 = t637;
    *(uint8_t*)0x7fff001fee14 = t638;
    *(uint8_t*)0x7fff001fee13 = t639;
    *(uint8_t*)0x7fff001fee12 = t640;
    *(uint8_t*)0x7fff001fee11 = t641;
    *(uint64_t*)0x7fff001fee10 = v7988;

    // 0x14088d358: and edi, edx
    *(bytes<0>*)<sym> = t642;

    // 0x14088d379: lea ebx, [r10 + rdx]
    *(bytes<0>*)<sym> = t643;

    // 0x14088d37d: or r10d, edx
    *(bytes<0>*)<sym> = t643;

    // 0x14088d382: cmp ecx, edi
    *(bytes<0>*)<sym> = t644;

    // 0x14088d38a: cmp eax, edi
    *(bytes<0>*)<sym> = t644;

    // 0x14088d38f: add ebx, esi
    *(bytes<0>*)<sym> = t645;

    // 0x14088d393: and edi, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x14088d396: sub ebx, r10d
    *(bytes<0>*)<sym> = t647;

    // 0x14088d399: sub ebx, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x14088d39b: and r9d, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x14088d3a9: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t650;
    *(uint8_t*)0x7fff001fedae = t651;
    *(uint8_t*)0x7fff001fedad = t652;
    *(uint8_t*)0x7fff001fedac = t653;
    *(uint8_t*)0x7fff001fedab = t654;
    *(uint8_t*)0x7fff001fedaa = t655;
    *(uint8_t*)0x7fff001feda9 = t656;
    *(uint64_t*)0x7fff001feda8 = v8183;

    // 0x14088d3b4: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8201;

    // 0x14088d3be: cmp r12d, edi
    *(bytes<0>*)<sym> = t657;

    // 0x14088d3dd: mov qword ptr [r12 + r15], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8242;

    // 0x14088d3e1: add edx, esi
    *(bytes<0>*)<sym> = t658;

    // 0x14088d3e3: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t659;

    // 0x14088d3f2: cmp r9d, edi
    *(bytes<0>*)<sym> = t660;

    // 0x14088d400: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t661;
    *(uint8_t*)0x7fff001fee46 = t662;
    *(uint8_t*)0x7fff001fee45 = t663;
    *(uint8_t*)0x7fff001fee44 = t664;
    *(uint8_t*)0x7fff001fee43 = t665;
    *(uint8_t*)0x7fff001fee42 = t666;
    *(uint8_t*)0x7fff001fee41 = t667;
    *(uint64_t*)0x7fff001fee40 = v8297;

    // 0x14088d40a: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t668;
    *(uint8_t*)0x7fff001fee4e = t669;
    *(uint8_t*)0x7fff001fee4d = t670;
    *(uint8_t*)0x7fff001fee4c = t671;
    *(uint8_t*)0x7fff001fee4b = t672;
    *(uint8_t*)0x7fff001fee4a = t673;
    *(uint8_t*)0x7fff001fee49 = t674;
    *(uint64_t*)0x7fff001fee48 = v8310;

    // 0x14088d415: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t675;
    *(uint8_t*)0x7fff001fee76 = t676;
    *(uint8_t*)0x7fff001fee75 = t677;
    *(uint8_t*)0x7fff001fee74 = t678;
    *(uint8_t*)0x7fff001fee73 = t679;
    *(uint8_t*)0x7fff001fee72 = t680;
    *(uint8_t*)0x7fff001fee71 = t681;
    *(uint64_t*)0x7fff001fee70 = v8323;

    // 0x14088d41d: mov qword ptr [r11 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v8336;

    // 0x14088d428: mov qword ptr [r11 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8349;

    // 0x14088d432: add r10d, ecx
    *(bytes<0>*)<sym> = t682;

    // 0x14088d435: neg r10d
    *(bytes<0>*)<sym> = t683;

    // 0x14088d438: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t684;

    // 0x14088d468: movzx ecx, r9b
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x14088d4c2: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t687;
    *(uint8_t*)0x7fff001fef2e = t688;
    *(uint8_t*)0x7fff001fef2d = t689;
    *(uint8_t*)0x7fff001fef2c = t690;
    *(uint8_t*)0x7fff001fef2b = t691;
    *(uint8_t*)0x7fff001fef2a = t692;
    *(uint8_t*)0x7fff001fef29 = t693;
    *(uint64_t*)0x7fff001fef28 = v8563;

    // 0x14088d52f: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t694;
    *(uint8_t*)0x7fff001fef36 = t695;
    *(uint8_t*)0x7fff001fef35 = t696;
    *(uint8_t*)0x7fff001fef34 = t697;
    *(uint8_t*)0x7fff001fef33 = t698;
    *(uint8_t*)0x7fff001fef32 = t699;
    *(uint8_t*)0x7fff001fef31 = t700;
    *(uint64_t*)0x7fff001fef30 = v8698;

    // 0x14088d54f: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v8733;

    // 0x14088d644: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t701;
    *(uint8_t*)0x7fff001fef66 = t702;
    *(uint8_t*)0x7fff001fef65 = t703;
    *(uint8_t*)0x7fff001fef64 = t704;
    *(uint8_t*)0x7fff001fef63 = t705;
    *(uint8_t*)0x7fff001fef62 = t706;
    *(uint8_t*)0x7fff001fef61 = t707;
    *(uint64_t*)0x7fff001fef60 = v8960;

    // 0x14088d677: mov qword ptr [r12 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = t708;
    *(uint8_t*)0x7fff001fef6e = t709;
    *(uint8_t*)0x7fff001fef6d = t710;
    *(uint8_t*)0x7fff001fef6c = t711;
    *(uint8_t*)0x7fff001fef6b = t712;
    *(uint8_t*)0x7fff001fef6a = t713;
    *(uint8_t*)0x7fff001fef69 = t714;
    *(uint64_t*)0x7fff001fef68 = v9037;

    // 0x14088d6b9: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t715;
    *(uint8_t*)0x7fff001fef9e = t716;
    *(uint8_t*)0x7fff001fef9d = t717;
    *(uint8_t*)0x7fff001fef9c = t718;
    *(uint8_t*)0x7fff001fef9b = t719;
    *(uint8_t*)0x7fff001fef9a = t720;
    *(uint8_t*)0x7fff001fef99 = t721;
    *(uint64_t*)0x7fff001fef98 = v9122;

    // 0x14088d6fc: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t722;
    *(uint8_t*)0x7fff001fefb6 = t723;
    *(uint8_t*)0x7fff001fefb5 = t724;
    *(uint8_t*)0x7fff001fefb4 = t725;
    *(uint8_t*)0x7fff001fefb3 = t726;
    *(uint8_t*)0x7fff001fefb2 = t727;
    *(uint8_t*)0x7fff001fefb1 = t728;
    *(uint64_t*)0x7fff001fefb0 = v9217;

    // 0x14088d79b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t729;
    *(uint8_t*)0x7fff001fefde = t730;
    *(uint8_t*)0x7fff001fefdd = t731;
    *(uint8_t*)0x7fff001fefdc = t732;
    *(uint8_t*)0x7fff001fefdb = t733;
    *(uint8_t*)0x7fff001fefda = t734;
    *(uint8_t*)0x7fff001fefd9 = t735;
    *(uint64_t*)0x7fff001fefd8 = v9388;

    // 0x140409319: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x93;
    *(uint64_t*)0x7fff001fee38 = 0x14040931e;

    // 0x140409326: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x14040932a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v9643;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v9651;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t736;
    *(uint8_t*)0x7fff001fefe6 = t737;
    *(uint8_t*)0x7fff001fefe5 = t738;
    *(uint8_t*)0x7fff001fefe4 = t739;
    *(uint8_t*)0x7fff001fefe3 = t740;
    *(uint8_t*)0x7fff001fefe2 = t741;
    *(uint8_t*)0x7fff001fefe1 = t742;
    *(uint64_t*)0x7fff001fefe0 = v9683;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t743;
    *(uint8_t*)0x7fff001fefde = t744;
    *(uint8_t*)0x7fff001fefdd = t745;
    *(uint8_t*)0x7fff001fefdc = t746;
    *(uint8_t*)0x7fff001fefdb = t747;
    *(uint8_t*)0x7fff001fefda = t748;
    *(uint8_t*)0x7fff001fefd9 = t749;
    *(uint64_t*)0x7fff001fefd8 = v9681;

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
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;
```
